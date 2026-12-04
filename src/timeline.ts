/**
 * Showreel timeline — first 60 seconds.
 *
 * TIMING AUTHORITY: script/narration_timestamps.txt (provided transcript,
 * mirrored to narration.json/srt). Beat boundaries = midpoints of narration
 * gaps. Characters enter on their spoken names; captions quote the spoken
 * line (orthography matches narration: হইছিল style).
 *
 * First-minute structure (from transcript):
 *   0.00–1.69  title
 *   2.33–6.49  "আমাদের বাড়িতে এক ঈদে… রান্না হইছিল।"
 *   7.09–13.09 "একটা বড়, একটা ছোট।" + which chicken went where
 *   13.76–21.39 trouble between brothers (এক বছর কথা কয় নাই)
 *   22.29–35.22 age six + meat-piece reflection + "এখন বুঝি"
 *   36.21–46.05 family roll-call (দাদী→জামাল→কামাল→জাহানারা→সালমা→আমি)
 *   46.72–60.53 জাহানারা বড় চাচি / childlessness / village gossip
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
    until: s(2.01),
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
    from: s(2.01),
    until: s(6.79),
    stage: "s1_kitchen_eid",
    caption: "আমাদের বাড়িতে এক ঈদে… রান্না হইছিল।",
    chars: [
      { id: "salma_front", x: 0.18, y: 0.56, scale: 0.85, enter: s(2.4) },
      { id: "hasna_front", x: 0.78, y: 0.55, scale: 0.85, enter: s(3.5) },
    ],
    cam: { fromScale: 1.0, toScale: 1.07, fromX: 0, toX: -30 },
    sfx: [{ name: "fire", at: s(2.05) }],
  },
  {
    id: "two-chickens",
    from: s(6.79),
    until: s(13.43),
    stage: "s2_courtyard_rice",
    caption: "একটা বড়, একটা ছোট — বড়টা ছোট বউয়ের ঘরে",
    chars: [
      { id: "ami_front", x: 0.5, y: 0.56, scale: 0.9, enter: s(7.1) },
    ],
    cam: { fromScale: 1.08, toScale: 1.0, fromX: 20, toX: 0 },
    sfx: [{ name: "birds", at: s(6.9) }],
  },
  {
    id: "trouble",
    from: s(13.43),
    until: s(21.84),
    stage: "s3_veranda_day",
    caption: "ঝামেলা হইছিল… দুই ভাই প্রায় এক বছর কথা কয় নাই",
    chars: [
      { id: "jamal_front", x: 0.22, y: 0.56, scale: 0.88, enter: s(13.9) },
      { id: "kamal_front", x: 0.72, y: 0.56, scale: 0.88, enter: s(15.2) },
      { id: "jahanara_front", x: 0.47, y: 0.57, scale: 0.8, enter: s(16.8) },
    ],
    cam: { fromScale: 1.0, toScale: 1.05, fromX: -20, toX: 20 },
    sfx: [{ name: "whoosh", at: s(13.43) }],
  },
  {
    id: "age-six",
    from: s(21.84),
    until: s(35.72),
    stage: "s7_village_lane",
    caption: "তখন আমার বয়স ছয় বছর… এখন বুঝি",
    chars: [
      { id: "ami_front", x: 0.5, y: 0.55, scale: 0.95, enter: s(22.4) },
      { id: "salma_front", x: 0.28, y: 0.57, scale: 0.8, enter: s(27.0) },
    ],
    cam: { fromScale: 1.05, toScale: 1.0, fromX: 30, toX: -10 },
    sfx: [{ name: "whoosh", at: s(21.84) }],
  },
  {
    id: "roll-call",
    from: s(35.72),
    until: s(46.39),
    stage: "s4_dining_evening",
    caption: "দাদী হাসনা বেগম · জামাল · কামাল · জাহানারা · সালমা",
    chars: [
      { id: "hasna_front", x: 0.1, y: 0.57, scale: 0.72, enter: s(36.5) },
      { id: "jamal_front", x: 0.26, y: 0.57, scale: 0.72, enter: s(39.8) },
      { id: "kamal_front", x: 0.42, y: 0.57, scale: 0.72, enter: s(41.2) },
      { id: "jahanara_front", x: 0.58, y: 0.57, scale: 0.72, enter: s(42.8) },
      { id: "salma_front", x: 0.74, y: 0.57, scale: 0.72, enter: s(44.6) },
      { id: "ami_front", x: 0.9, y: 0.57, scale: 0.72, enter: s(45.6) },
    ],
    cam: { fromScale: 1.0, toScale: 1.06, fromX: 0, toX: 0 },
    sfx: [{ name: "whoosh", at: s(35.72) }],
  },
  {
    id: "jahanara",
    from: s(46.39),
    until: s(60.0),
    stage: "s5_sewing_room",
    caption: "জাহানারা বড় চাচি · বিয়ের তেরো বছর, সন্তান হয় নাই",
    chars: [
      { id: "jahanara_front", x: 0.4, y: 0.56, scale: 0.85, enter: s(46.8) },
      { id: "ami_front", x: 0.78, y: 0.6, scale: 0.62, enter: s(53.5) },
    ],
    cam: { fromScale: 1.0, toScale: 1.06, fromX: 0, toX: -20 },
    sfx: [
      { name: "whoosh", at: s(46.39) },
      { name: "shimmer", at: s(58.0) },
    ],
  },
];
