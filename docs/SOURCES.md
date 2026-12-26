# Source Map: Beyond Social Apps

Li Houchen's chinagrassroot is Douyin-only by necessity: under censorship,
short-video comments are one of the few observable grassroots channels.
Japan has no speech blockade, so the observable record is far wider.
Restricting this project to social apps would waste that. Sources are
organized in three discourse layers plus a sentinel layer. Each layer keeps
its own denominator; layers are never pooled into one percentage.
The research payoff is cross-layer timing: who says it first, and how a
frame travels (academia -> media -> grassroots, or grassroots -> media ->
policy), with dates.

## Layer A: Grassroots (mood, vernacular naming)
What ordinary people say in their own words. Coded for mood clusters,
stance, attribution, folk-theory naming.
- YouTube JP comments (pilot done: 46 channels, 245 videos, 22,052 comments)
- 5ch / nanJ public archives, matome sites (historical depth, naming genealogy)
- Hatena Bookmark comments, Hatena Anonymous Diary (masuda)
- note, Qiita/Zenn (creator/engineer vernacular)
- X JP (small-sample cross-check only; paid API, weak reproducibility)
- Nico Nico Douga comments / Nico Nico Daihyakka revision history
  (when a term was born and how its definition drifted)

## Layer B: Media & commentary (frame production)
Professional discourse producers. Coded for frames/claims, not mood:
what problem definition, causal story, and remedy each outlet pushes,
and when it shifts.
- National papers: Asahi, Yomiuri, Nikkei, Mainichi, Sankei, Tokyo Shimbun
  (editorials + commentary columns are the cleanest signal; news text is
  event-driven noise)
- Magazines: Bungei Shunju, Chuo Koron, Sekai, Seiron, Voice, Toyo Keizai,
  Diamond, Nikkei Business, President, Spa!, Shukan Bunshun/Shincho
- Broadcast commentary: NHK special/documentary transcripts, news-show
  commentator segments where transcripts exist
- Web media: NewsPicks comments, JBpress, Diamond Online, Toyo Keizai
  Online, PRESIDENT Online, Gendai Business, Bunshun Online
- Individual commentators with archives: economists, sociologists,
  political scientists writing columns/newsletters (track per author)

## Layer C: Institutional (what power believes / funds)
Primary sources for intellectual history: what institutions measure, fund,
and officially worry about. Coded for categories and budgets, which reveal
assumptions better than rhetoric.
- Academia: CiNii / J-STAGE (sociology, economics, political science),
  university repositories, academic society journals; National Diet Library
  Digital Collections for pre-web depth
- Government: Cabinet Office public-opinion surveys (long time series),
  white papers (MIC Information & Communications, MHLW, METI, MLIT),
  council reports (shingikai), BOJ outlook and regional reports
- Think tanks / research institutes: NRI, MRI, Mizuho Research,
  Daiwa Institute of Research, JRI, RIETI, NIRA
- Industry & VC: JVCA statistics, INITIAL (STARTUP DB), Nikkei VC survey,
  major fund theses/portfolios (Coral Capital, ANRI, Globis Capital,
  JAFCO, UTEC) - where money bets is a revealed forecast of the future
- Labor/business orgs: Rengo, Keidanren, Doyukai policy proposals;
  union publications for the worker-side institutional voice

## Sentinel layer (leads only, never in denominators)
- FB/IG/Threads Japanese daily push (non-reproducible sampling)
- Trending terms, bookstore rankings, prize lists (signal for what to
  sample next, not evidence)

## Collector implications
- Every source enters through the same raw_items contract;
  cohort_type carries layer + stratum (e.g. A:youtube:work,
  B:editorial:asahi, C:vc:thesis). Denominators stay per-cohort.
- Layer B/C items are long-form: chunk by paragraph/claim before coding;
  code claims (problem/causal/remedy) with evidence_span, not mood.
- Historical depth differs by layer: C and B archives reach decades back
  (surveys, editorials, white papers), A is mostly 2010s+. Time-series
  alignment must state each layer's coverage window.
- Access discipline: public pages and legitimately held subscriptions only;
  no paywall bypass. Store metadata + short excerpts + coding locally;
  never redistribute full text. Raw corpus stays local per repo boundary.
- Sampling frames are versioned like the channel registry: outlet/author/
  series lists are method, published with results (names and counts,
  not content).

## Sequencing
1. Layer A pilot (done) -> codebook v1 -> full coding -> cloud map v1.
2. Layer B editorial/commentary frame tracking for the same period,
   so grassroots clusters can be dated against media frames.
3. Layer C annual series (surveys, white papers, VC) as the slow-variable
   backdrop; academic literature as naming/periodization reference.
