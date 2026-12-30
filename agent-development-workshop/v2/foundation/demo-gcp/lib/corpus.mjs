/**
 * Seed corpus modeled faithfully on Poetry / 声律华章's 978-poem knowledge base.
 * Maintains a live mutable index so Demo 5B's ancient-book OCR ingestion genuinely
 * feeds straight back into Demo 1's retrieval index at runtime.
 */

const SEED_POEMS = [
  {
    id: "sushi-shuidiao",
    title: "水调歌头·明月几时有",
    author: "苏轼",
    dynasty: "宋",
    form: "词",
    content: "明月几时有？把酒问青天。不知天上宫阙，今夕是何年。但愿人长久，千里共婵娟。",
    tags: ["中秋", "明月", "怀人", "长久", "愿望", "苏轼"],
    source: "poetry-corpus/song/sushi-001",
    baseRank: 18,
    embeddingHint: 0.96,
  },
  {
    id: "sushi-jianyue",
    title: "中秋月",
    author: "苏轼",
    dynasty: "宋",
    form: "七绝",
    content: "暮云收尽溢清寒，银汉无声转玉盘。此生此夜不长好，明月明年何处看。",
    tags: ["中秋", "明月", "怀人", "苏轼"],
    source: "poetry-corpus/song/sushi-002",
    baseRank: 112,
    embeddingHint: 0.89,
  },
  {
    id: "sushi-chibi",
    title: "念奴娇·赤壁怀古",
    author: "苏轼",
    dynasty: "宋",
    form: "词",
    content: "大江东去，浪淘尽，千古风流人物。人生如梦，一尊还酹江月。",
    tags: ["江月", "怀古", "中秋", "明月", "苏轼"],
    source: "poetry-corpus/song/sushi-003",
    baseRank: 145,
    embeddingHint: 0.82,
  },
  {
    id: "zhangjiuling-wangyue",
    title: "望月怀远",
    author: "张九龄",
    dynasty: "唐",
    form: "五律",
    content: "海上生明月，天涯共此时。情人怨遥夜，竟夕起相思。",
    tags: ["中秋", "明月", "怀人", "思念"],
    source: "poetry-corpus/tang/zhangjiuling-001",
    baseRank: 24,
    embeddingHint: 0.93,
  },
  {
    id: "libai-jingyesi",
    title: "静夜思",
    author: "李白",
    dynasty: "唐",
    form: "五绝",
    content: "床前明月光，疑是地上霜。举头望明月，低头思故乡。",
    tags: ["明月", "思乡", "李白"],
    source: "poetry-corpus/tang/libai-001",
    baseRank: 9,
    embeddingHint: 0.91,
  },
  {
    id: "libai-huanghelou",
    title: "黄鹤楼送孟浩然之广陵",
    author: "李白",
    dynasty: "唐",
    form: "七绝",
    content: "故人西辞黄鹤楼，烟花三月下扬州。孤帆远影碧空尽，唯见长江天际流。",
    tags: ["黄鹤楼", "送别", "长江", "李白"],
    source: "poetry-corpus/tang/libai-002",
    baseRank: 31,
    embeddingHint: 0.88,
  },
  {
    id: "liqingzhao-shengshengman",
    title: "声声慢·寻寻觅觅",
    author: "李清照",
    dynasty: "宋",
    form: "词",
    content: "寻寻觅觅，冷冷清清，凄凄惨惨戚戚。雁过也，正伤心，却是旧时相识。",
    tags: ["秋", "怀人", "李清照"],
    source: "poetry-corpus/song/liqingzhao-001",
    baseRank: 134,
    embeddingHint: 0.79,
  },
  {
    id: "baijuyi-fude",
    title: "赋得古原草送别",
    author: "白居易",
    dynasty: "唐",
    form: "五律",
    content: "离离原上草，一岁一枯荣。野火烧不尽，春风吹又生。",
    tags: ["春风", "送别", "白居易"],
    source: "poetry-corpus/tang/baijuyi-001",
    baseRank: 162,
    embeddingHint: 0.85,
  },
];

export const CORPUS_STATS = {
  totalPoems: 978,
  rawBaiJuyiShare: "0.57%",
  balancedTargetPerPoet: 120,
  balancedShare: "~12%",
  empiricalFloor: "~5%",
};

let liveIndex = [...SEED_POEMS];
const l1Cache = new Map();

export function getCorpus() {
  return liveIndex;
}

export function resetCorpus() {
  liveIndex = [...SEED_POEMS];
  l1Cache.clear();
}

export function ingestDocument(doc) {
  const idx = liveIndex.findIndex((p) => p.id === doc.id);
  if (idx >= 0) liveIndex[idx] = doc;
  else liveIndex.push(doc);
  // Invalidate L1 cache on index change (M08/M09 hygiene)
  l1Cache.clear();
  return { totalIndexed: liveIndex.length, doc };
}

function scorePoem(query, poem) {
  const q = String(query || "");
  let score = 0;
  for (const t of poem.tags) {
    if (q.includes(t)) score += 0.25;
  }
  if (q.includes(poem.author)) score += 0.3;
  if (q.includes(poem.title.split("·")[0])) score += 0.35;
  for (const ch of ["月", "秋", "愿", "长", "久", "春", "风", "江", "楼"]) {
    if (q.includes(ch) && (poem.content.includes(ch) || poem.title.includes(ch))) score += 0.08;
  }
  return Math.min(0.99, Number((poem.embeddingHint * 0.55 + score).toFixed(2)));
}

export function searchCorpus({ query, author = "", dynasty = "", filterMode = "pre", limit = 3 }) {
  const matchesAuthor = (p) => (!author ? true : p.author === author);
  const matchesDynasty = (p) => (!dynasty ? true : p.dynasty === dynasty);

  if (filterMode === "post") {
    // Reproduces the real CloudBase limit:100 post-filter failure mode (SCAR-6):
    // global top-100 ranks crowd out selective/low-share authors (baseRank > 100).
    const globalTop100 = liveIndex
      .filter((p) => p.baseRank <= 100)
      .sort((a, b) => a.baseRank - b.baseRank);
    return globalTop100
      .filter((p) => matchesAuthor(p) && matchesDynasty(p))
      .map((p) => ({ ...p, score: scorePoem(query, p) }))
      .slice(0, limit);
  }

  return liveIndex
    .filter((p) => matchesAuthor(p) && matchesDynasty(p))
    .map((p) => ({ ...p, score: scorePoem(query, p) }))
    .sort((a, b) => b.score - a.score || a.baseRank - b.baseRank)
    .slice(0, limit);
}

export function getCache(key) {
  return l1Cache.get(key) || null;
}

export function setCache(key, value) {
  l1Cache.set(key, { value, cachedAt: new Date().toISOString() });
}

export function clearCache() {
  l1Cache.clear();
}
