import type { ReactNode } from "react";
import type { Picture } from "./model";

const SKY = "#dcebf5";
const HILL = "#a9c4a4";
const NEAR_HILL = "#86aa84";
const WATER = "#5d93b8";
const STONE = "#c9c3b6";
const DARK = "#2f3b46";
const ROOF = "#a8452f";
const WALL = "#f4ead8";

const house = (x: number, y: number, width: number, height: number) => (
  <g key={`${x}-${y}`}>
    <rect x={x} y={y} width={width} height={height} fill={WALL} />
    <path d={`M${x - 4} ${y} L${x + width / 2} ${y - width * 0.45} L${x + width + 4} ${y} Z`} fill={ROOF} />
    <rect x={x + width * 0.2} y={y + 12} width={width * 0.2} height="12" fill={DARK} />
    <rect x={x + width * 0.6} y={y + 12} width={width * 0.2} height="12" fill={DARK} />
  </g>
);

const person = (x: number, y: number) => (
  <g key={x}>
    <circle cx={x} cy={y - 30} r="6" fill={DARK} />
    <path d={`M${x} ${y - 24} V${y - 8} M${x} ${y - 19} L${x + 14} ${y - 24} M${x - 6} ${y} L${x} ${y - 9} L${x + 6} ${y}`} stroke={DARK} strokeWidth="5" fill="none" strokeLinecap="round" />
  </g>
);

const SCENES: Record<Picture["drawing"], ReactNode> = {
  road: (
    <>
      <path d="M0 110 Q90 50 190 105 T360 90 V220 H0 Z" fill={HILL} />
      <path d="M200 112 H360 V160 H230 Z" fill={WATER} />
      <path d="M0 150 Q120 110 230 150 T360 165 V220 H0 Z" fill={NEAR_HILL} />
      <path d="M300 112 L304 62 H316 L320 112 Z" fill="#fff" />
      <path d="M302 90 H318 L319 100 H301 Z" fill={ROOF} />
      <rect x="302" y="52" width="16" height="11" fill={DARK} />
      <path d="M70 220 C120 170 250 190 236 156 C230 140 262 132 282 126 L288 129 C270 138 250 142 258 156 C280 196 200 190 180 220 Z" fill={DARK} />
      <path d="M124 220 C160 180 262 192 246 156 C242 142 266 135 284 128" fill="none" stroke="#fff" strokeWidth="3" strokeDasharray="12 9" />
    </>
  ),
  bridge: (
    <>
      <path d="M0 96 Q110 40 200 88 T360 74 V160 H0 Z" fill={HILL} />
      <rect y="150" width="360" height="70" fill={WATER} />
      <path
        d="M0 92 H360 V176 H336 V160 A42 42 0 0 0 252 160 V176 H222 V160 A42 42 0 0 0 138 160 V176 H108 V160 A42 42 0 0 0 24 160 V176 H0 Z"
        fill={STONE}
      />
      <path d="M0 86 H360 V96 H0 Z" fill={DARK} />
      <path d="M24 160 A42 42 0 0 1 108 160 M138 160 A42 42 0 0 1 222 160 M252 160 A42 42 0 0 1 336 160" fill="none" stroke="#8f897c" strokeWidth="5" />
      <path d="M30 196 H90 M150 204 H230 M270 194 H330" stroke="#b9d5e6" strokeWidth="4" strokeLinecap="round" />
    </>
  ),
  station: (
    <>
      <path d="M0 120 Q120 70 240 112 T360 100 V220 H0 Z" fill={HILL} />
      <rect x="40" y="70" width="170" height="92" fill={WALL} />
      <path d="M30 70 L60 44 H190 L220 70 Z" fill={ROOF} />
      <circle cx="125" cy="58" r="10" fill="#fff" stroke={DARK} strokeWidth="3" />
      <path d="M125 58 V52 M125 58 H130" stroke={DARK} strokeWidth="2" />
      <path d="M60 162 V112 H82 V162 Z M114 162 V112 H136 V162 Z M168 162 V112 H190 V162 Z" fill={DARK} />
      <path d="M214 92 H344 V100 H214 Z M236 100 H242 V162 H236 Z M318 100 H324 V162 H318 Z" fill={DARK} />
      <rect y="160" width="360" height="10" fill={STONE} />
      <rect y="170" width="360" height="50" fill="#8b8f8c" />
      <path d="M96 138 H330 Q352 140 356 176 V190 H96 Z" fill="#17694a" />
      <path d="M110 148 H142 V166 H110 Z M154 148 H186 V166 H154 Z M198 148 H230 V166 H198 Z M242 148 H274 V166 H242 Z M312 148 H330 Q338 152 341 166 H312 Z" fill={SKY} />
      <path d="M0 200 H360" stroke={DARK} strokeWidth="5" />
      <path d="M130 195 h.1 M170 195 h.1 M270 195 h.1 M310 195 h.1" stroke={DARK} strokeWidth="13" strokeLinecap="round" />
    </>
  ),
  town: (
    <>
      <path d="M0 110 Q80 40 180 96 T360 70 V220 H0 Z" fill={HILL} />
      {[house(18, 116, 50, 60), house(78, 104, 44, 72), house(230, 108, 48, 68), house(288, 120, 54, 56)]}
      <rect x="156" y="60" width="42" height="118" fill={STONE} />
      <path d="M150 60 L177 22 L204 60 Z" fill={DARK} />
      <circle cx="177" cy="84" r="13" fill="#fff" stroke={DARK} strokeWidth="3" />
      <path d="M177 84 V76 M177 84 H184" stroke={DARK} strokeWidth="3" />
      {[house(42, 148, 56, 44), house(112, 152, 50, 40), house(198, 148, 58, 44), house(268, 154, 52, 38)]}
      <rect y="190" width="360" height="30" fill={STONE} />
    </>
  ),
  ferry: (
    <>
      <path d="M0 92 Q100 44 210 88 T360 78 V130 H0 Z" fill={HILL} />
      <rect y="118" width="360" height="102" fill={WATER} />
      <path d="M0 118 H40 L26 136 H0 Z M360 118 H318 L334 136 H360 Z" fill={NEAR_HILL} />
      <path d="M22 88 V130 M338 88 V130" stroke={DARK} strokeWidth="7" />
      <path d="M22 96 Q180 124 338 96" fill="none" stroke={DARK} strokeWidth="3" />
      <path d="M84 156 H278 L262 184 H100 Z" fill="#7a5230" />
      <rect x="190" y="122" width="58" height="22" fill={ROOF} />
      <circle cx="204" cy="148" r="9" fill={WALL} stroke={DARK} strokeWidth="4" />
      <circle cx="236" cy="148" r="9" fill={WALL} stroke={DARK} strokeWidth="4" />
      {[person(116, 156), person(150, 156)]}
      <path d="M20 200 H90 M130 206 H220 M260 198 H340" stroke="#b9d5e6" strokeWidth="4" strokeLinecap="round" />
    </>
  ),
};

/** Pass an empty description where the picture only repeats the words beside it. */
export const Drawing = ({ name, description }: { name: Picture["drawing"]; description: string }) => (
  <svg
    className="drawing"
    viewBox="0 0 360 220"
    {...(description ? { role: "img", "aria-label": `Drawing: ${description}` } : { "aria-hidden": true })}
  >
    <rect width="360" height="220" fill={SKY} />
    {SCENES[name]}
  </svg>
);
