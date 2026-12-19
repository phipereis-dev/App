import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing } from "remotion";

// fontes guardadas em public/fonts (licença OFL)
const ARCHIVO = "Archivo Black";
const MONT = "Montserrat";
loadFont({ family: ARCHIVO, url: staticFile("fonts/ArchivoBlack.ttf") });
loadFont({ family: MONT, url: staticFile("fonts/Montserrat-800.ttf"), weight: "800" });

const YELLOW = "#FFD400";
const BLUE = "#1E90FF";
const INK = "#0b0b0f";

// Vinheta de abertura do canal "Fala Sério?!" (4 s)
export const Vinheta: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // faixa amarela entra varrendo a tela
  const wipe = interpolate(frame, [0, 14], [-110, 0], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  // ponto de interrogação gigante gira e cai
  const q = spring({ frame: frame - 8, fps, config: { damping: 9, stiffness: 120 } });
  // palavras do logo
  const w1 = spring({ frame: frame - 18, fps, config: { damping: 12 } });
  const w2 = spring({ frame: frame - 26, fps, config: { damping: 10 } });
  const bang = spring({ frame: frame - 36, fps, config: { damping: 6, stiffness: 200 } });
  // slogan
  const tag = interpolate(frame, [48, 62], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  // saída
  const out = interpolate(frame, [104, 120], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const shake = frame >= 36 && frame < 46 ? Math.sin(frame * 3.1) * (46 - frame) * 1.2 : 0;

  return (
    <AbsoluteFill style={{ backgroundColor: INK, overflow: "hidden" }}>
      {/* faixas diagonais */}
      <AbsoluteFill style={{ transform: `translateX(${wipe}%) skewX(-12deg)` }}>
        <div style={{ position: "absolute", left: "8%", width: "84%", top: 0, bottom: 0, background: YELLOW }} />
        <div style={{ position: "absolute", left: "4%", width: "3%", top: 0, bottom: 0, background: BLUE }} />
      </AbsoluteFill>

      {/* interrogação de fundo */}
      <div
        style={{
          position: "absolute", right: 150, top: 40, fontSize: 900, lineHeight: 1,
          fontFamily: ARCHIVO, color: "rgba(0,0,0,0.12)",
          transform: `translateY(${(1 - q) * -700}px) rotate(${(1 - q) * -90 + 12}deg)`,
        }}
      >
        ?
      </div>

      {/* logo */}
      <AbsoluteFill
        style={{
          justifyContent: "center", alignItems: "center", flexDirection: "column",
          transform: `translate(${shake}px, ${out * -80}px) scale(${1 + out * 0.4})`, opacity: 1 - out,
        }}
      >
        <div style={{ display: "flex", alignItems: "baseline", gap: 40, fontFamily: ARCHIVO, fontSize: 200, color: INK, letterSpacing: -6 }}>
          <span style={{ transform: `translateY(${(1 - w1) * 300}px)`, opacity: w1 }}>FALA</span>
          <span style={{ transform: `translateY(${(1 - w2) * 300}px)`, opacity: w2 }}>SÉRIO</span>
          <span style={{ color: BLUE, display: "inline-block", transform: `scale(${bang}) rotate(${(1 - bang) * 40}deg)` }}>?!</span>
        </div>
        <div
          style={{
            marginTop: 10, background: INK, color: YELLOW, fontFamily: MONT, fontWeight: 800,
            fontSize: 48, padding: "12px 36px", borderRadius: 12, letterSpacing: 4,
            opacity: tag, transform: `translateY(${(1 - tag) * 30}px)`,
          }}
        >
          CURIOSIDADES QUE VOCÊ NÃO ACREDITA
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
