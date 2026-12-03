import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { BEATS, Beat, FPS } from "./timeline";

const stageSrc = (id: string) => staticFile(`assets/stages/${id}.svg`);
const charSrc = (id: string) => staticFile(`assets/chars/${id}.svg`);

const Camera: React.FC<{
  beat: Beat;
  children: React.ReactNode;
}> = ({ beat, children }) => {
  const frame = useCurrentFrame();
  const local = frame - beat.from;
  const dur = Math.max(1, beat.until - beat.from);
  const t = Math.min(1, Math.max(0, local / dur));
  const scale = interpolate(t, [0, 1], [beat.cam.fromScale, beat.cam.toScale]);
  const x = interpolate(t, [0, 1], [beat.cam.fromX, beat.cam.toX]);
  return (
    <AbsoluteFill
      style={{
        transform: `scale(${scale}) translateX(${x}px)`,
        transformOrigin: "50% 50%",
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

const Character: React.FC<{
  beat: Beat;
  char: Beat["chars"][number];
}> = ({ beat, char }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame - char.enter;
  if (local < 0) return null;
  // pop-in with spring-ish ease
  const enterT = Math.min(1, local / (fps * 0.45));
  const ease = 1 - Math.pow(1 - enterT, 3);
  const opacity = Math.min(1, local / (fps * 0.25));
  // gentle idle bob
  const bob = Math.sin((frame / fps) * 1.4 + char.x * 10) * 4;
  const w = 440 * char.scale * 0.62;
  const h = 640 * char.scale * 0.62;
  return (
    <div
      style={{
        position: "absolute",
        left: `${char.x * 100}%`,
        top: `${char.y * 100}%`,
        width: w,
        height: h,
        marginLeft: -w / 2,
        marginTop: -h / 2,
        opacity,
        transform: `translateY(${(1 - ease) * 40 + bob}px) scale(${0.92 + ease * 0.08})`,
        filter: "drop-shadow(0 14px 10px rgba(30,20,10,0.28))",
      }}
    >
      <Img
        src={charSrc(char.id)}
        style={{ width: "100%", height: "100%", objectFit: "contain" }}
      />
    </div>
  );
};

const Caption: React.FC<{ beat: Beat }> = ({ beat }) => {
  const frame = useCurrentFrame();
  if (!beat.caption) return null;
  const local = frame - beat.from;
  const dur = beat.until - beat.from;
  const fadeIn = Math.min(1, local / 12);
  const fadeOut = Math.min(1, Math.max(0, (dur - local) / 12));
  const opacity = Math.min(fadeIn, fadeOut);
  const isTitle = beat.id === "title";
  return (
    <AbsoluteFill
      style={{
        justifyContent: "flex-end",
        alignItems: "center",
        paddingBottom: isTitle ? 0 : 64,
        paddingTop: isTitle ? 0 : 0,
      }}
    >
      <div
        style={{
          opacity,
          background: isTitle
            ? "transparent"
            : "rgba(40, 32, 28, 0.72)",
          color: isTitle ? "#f7f2e7" : "#f7f2e7",
          fontFamily:
            "'Noto Sans Bengali', 'Noto Sans', 'SolaimanLipi', sans-serif",
          fontSize: isTitle ? 88 : 42,
          fontWeight: isTitle ? 700 : 600,
          padding: isTitle ? 0 : "16px 44px",
          borderRadius: isTitle ? 0 : 18,
          letterSpacing: isTitle ? 1 : 0,
          textAlign: "center",
          lineHeight: 1.35,
          maxWidth: "86%",
          textShadow: isTitle
            ? "0 6px 30px rgba(0,0,0,0.55)"
            : "0 2px 8px rgba(0,0,0,0.4)",
        }}
      >
        {beat.caption}
      </div>
    </AbsoluteFill>
  );
};

const BeatLayer: React.FC<{ beat: Beat }> = ({ beat }) => {
  return (
    <Sequence from={beat.from} durationInFrames={beat.until - beat.from} layout="none">
      <AbsoluteFill style={{ backgroundColor: "#1a1512" }}>
        <Camera beat={beat}>
          <AbsoluteFill>
            <Img
              src={stageSrc(beat.stage)}
              style={{
                width: "100%",
                height: "100%",
                objectFit: "cover",
              }}
            />
            {beat.chars.map((c) => (
              <Character key={`${beat.id}-${c.id}-${c.enter}`} beat={beat} char={c} />
            ))}
          </AbsoluteFill>
        </Camera>
        {/* vignette */}
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse at center, transparent 55%, rgba(20,14,10,0.35) 100%)",
            pointerEvents: "none",
          }}
        />
        <Caption beat={beat} />
      </AbsoluteFill>
    </Sequence>
  );
};

const SfxLayer: React.FC = () => {
  const items: { name: string; at: number }[] = [];
  for (const b of BEATS) {
    for (const s of b.sfx ?? []) items.push(s);
  }
  return (
    <>
      {items.map((s, i) => (
        <Sequence key={`${s.name}-${s.at}-${i}`} from={s.at} durationInFrames={FPS * 3} layout="none">
          <Audio
            src={staticFile(`media/sfx/${s.name}.wav`)}
            volume={(f) =>
              interpolate(f, [0, 8, Math.max(9, FPS * 2), FPS * 3], [0, 0.55, 0.35, 0], {
                extrapolateRight: "clamp",
              })
            }
          />
        </Sequence>
      ))}
    </>
  );
};

export const Showreel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#1a1512" }}>
      {/* Narration — the timing authority (full track; showreel uses first 60s) */}
      <Audio src={staticFile("media/Narration.mp3")} />
      {BEATS.map((b) => (
        <BeatLayer key={b.id} beat={b} />
      ))}
      <SfxLayer />
      {/* film grain-free flat look: none. Subtle bottom gradient for captions. */}
    </AbsoluteFill>
  );
};
