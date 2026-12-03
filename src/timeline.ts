/**
 * Showreel timeline — first 60 seconds.
 * Narration is the timing authority. Frame ranges are provisional until
 * narration v2 word timestamps are locked (then re-sync beats to JSON).
 *
 * Script beats (script/script.txt) for first minute:
 *  0.0–2.0  title
 *  2.0–6.5  "আমাদের বাড়িতে এক ঈদে… রান্না হয়েছিল"
 *  6.5–11.5 "একটা বড়, একটা ছোট" + which chicken went where
 * 11.5–37.5 trouble between brothers / narrator age six / meat pieces
 * 37.5–60.0 family roll-call (দাদী, জামাল, জাহানারা, কামাল, সালমা, আমি)
 */
export const FPS = 24;
export const SHOWREEL_SECONDS = 60;
export const SHOWREEL_FRAMES = SHOWREEL_SECONDS * FPS; // 1440

export type Beat = {
  id: string;
  /** start frame (inclusive) */
  from: number;
  /** end frame (exclusive) */
  until: number;
  stage: string; // asset id e.g. "s1_kitchen_eid"
  caption?: string;
  chars: { id: string; x: number; y: number; scale: number; enter: number }[];
  /** camera: subtle ken-burns */
  cam: { fromScale: number; toScale: number; fromX: number; toX: number };
  sfx?: { name: string; at: number }[];
};

const s = (sec: number) => Math.round(sec * FPS);

export const BEATS: Beat[] = [
  {
    id: "title",
    from: 0,
    until: s(2.0),
    stage: "s4_dining_evening",
    caption: "দুই বউয়ের জন্য দুইটা মুরগি",
    chars: [],
    cam: { fromScale: 1.06, toScale: 1.0, fromX: 0, toX: 0 },
    sfx: [
      { name: "pop", at: 0 },
      { name: "shimmer", at: s(0.15) },
    ],
  },
  {
    id: "kitchen-intro",
    from: s(2.0),
    until: s(6.5),
    stage: "s1_kitchen_eid",
    caption: "আমাদের বাড়িতে এক ঈদে…",
    chars: [
      { id: "salma_front", x: 0.18, y: 0.56, scale: 0.85, enter: s(2.3) },
      { id: "hasna_front", x: 0.78, y: 0.55, scale: 0.85, enter: s(3.2) },
    ],
    cam: { fromScale: 1.0, toScale: 1.07, fromX: 0, toX: -30 },
    sfx: [{ name: "fire", at: s(2.0) }],
  },
  {
    id: "two-chickens",
    from: s(6.5),
    until: s(11.5),
    stage: "s2_courtyard_rice",
    caption: "একটা বড়, একটা ছোট",
    chars: [
      { id: "ami_front", x: 0.5, y: 0.56, scale: 0.9, enter: s(6.8) },
    ],
    cam: { fromScale: 1.08, toScale: 1.0, fromX: 20, toX: 0 },
    sfx: [{ name: "birds", at: s(6.6) }],
  },
  {
    id: "trouble",
    from: s(11.5),
    until: s(24.0),
    stage: "s3_veranda_day",
    caption: "ঝামেলা হয়েছিল… দুই ভাই এক বছর কথা কয় নাই",
    chars: [
      { id: "jamal_front", x: 0.22, y: 0.56, scale: 0.88, enter: s(12.0) },
      { id: "kamal_front", x: 0.72, y: 0.56, scale: 0.88, enter: s(13.0) },
      { id: "jahanara_front", x: 0.47, y: 0.57, scale: 0.8, enter: s(15.0) },
    ],
    cam: { fromScale: 1.0, toScale: 1.05, fromX: -20, toX: 20 },
    sfx: [{ name: "whoosh", at: s(11.5) }],
  },
  {
    id: "age-six",
    from: s(24.0),
    until: s(37.5),
    stage: "s7_village_lane",
    caption: "তখন আমার বয়স ছয় বছর",
    chars: [
      { id: "ami_front", x: 0.5, y: 0.55, scale: 0.95, enter: s(24.5) },
      { id: "salma_front", x: 0.28, y: 0.57, scale: 0.8, enter: s(27.0) },
    ],
    cam: { fromScale: 1.05, toScale: 1.0, fromX: 30, toX: -10 },
    sfx: [{ name: "whoosh", at: s(24.0) }],
  },
  {
    id: "roll-call",
    from: s(37.5),
    until: s(60.0),
    stage: "s4_dining_evening",
    caption: "দাদী হাসনা বেগম · জামাল · জাহানারা · কামাল · সালমা",
    chars: [
      { id: "hasna_front", x: 0.1, y: 0.57, scale: 0.72, enter: s(38.5) },
      { id: "jamal_front", x: 0.26, y: 0.57, scale: 0.72, enter: s(41.0) },
      { id: "jahanara_front", x: 0.42, y: 0.57, scale: 0.72, enter: s(43.5) },
      { id: "kamal_front", x: 0.58, y: 0.57, scale: 0.72, enter: s(46.0) },
      { id: "salma_front", x: 0.74, y: 0.57, scale: 0.72, enter: s(48.5) },
      { id: "ami_front", x: 0.9, y: 0.57, scale: 0.72, enter: s(51.0) },
    ],
    cam: { fromScale: 1.0, toScale: 1.06, fromX: 0, toX: 0 },
    sfx: [{ name: "whoosh", at: s(37.5) }, { name: "shimmer", at: s(52.0) }],
  },
];
