import type { Cat } from '../data/cats';

export function CatArt({ cat, className = '' }: { cat: Cat; className?: string }) {
  const isBlack = cat.slug === 'the-boop-sentinel';
  return <svg className={`cat-art ${className}`} viewBox="0 0 300 340" role="img" aria-label={`${cat.name}, ${cat.title}`}>
    <ellipse cx="150" cy="314" rx="90" ry="14" fill="#211d19" opacity=".12" />
    <path d="M74 299 Q60 226 91 194 Q111 173 150 176 Q192 174 211 202 Q238 238 220 299 Q202 324 172 300 L168 263 L126 263 L119 301 Q91 321 74 299Z" fill={cat.coat} stroke="#24211e" strokeWidth="4" />
    <path d="M87 214 Q54 233 63 277 Q68 291 81 276 L103 243M207 215 Q238 230 236 266 Q231 282 219 268 L201 242" fill="none" stroke={isBlack?'#747982':'#49382d'} strokeWidth="12" strokeLinecap="round" />
    <path d="M86 117 L78 34 Q77 20 91 31 L132 69 Q151 61 171 69 L210 31 Q223 20 221 39 L214 119" fill={cat.coat} stroke="#24211e" strokeWidth="5" strokeLinejoin="round" />
    <path d="M93 54 L98 91 L123 75Z M205 54 L200 91 L177 75Z" fill={cat.accent} opacity=".9" />
    <ellipse cx="150" cy="129" rx="80" ry="72" fill={cat.coat} stroke="#24211e" strokeWidth="5" />
    <path d="M99 150 Q114 136 134 151 Q116 173 99 150Z M166 151 Q185 135 202 150 Q184 174 166 151Z" fill={cat.accent} opacity=".88" />
    <ellipse cx="119" cy="128" rx="13" ry="18" fill={cat.eye} /><ellipse cx="181" cy="128" rx="13" ry="18" fill={cat.eye} />
    <ellipse cx="121" cy="129" rx="4" ry="12" fill="#171717" /><ellipse cx="179" cy="129" rx="4" ry="12" fill="#171717" />
    <circle cx="117" cy="122" r="4" fill="white"/><circle cx="177" cy="122" r="4" fill="white"/>
    <path d="M144 157 Q150 151 156 157 Q150 165 144 157Z" fill="#bd7d78"/><path d="M150 164 Q147 177 136 177 M150 164 Q153 177 164 177" fill="none" stroke="#302a26" strokeWidth="3" strokeLinecap="round" />
    <path d="M110 165 L58 158 M110 175 L56 180 M190 165 L242 158 M190 175 L244 180" stroke="#302a26" strokeWidth="2" opacity=".65" />
    {cat.slug === 'the-lookout' && <path d="M91 93 Q105 75 128 84 Q111 98 93 104Z" fill="#fff4df"/>}
    {cat.slug === 'the-sun-chaser' && <g fill="none" stroke="#9e642b" strokeWidth="5" opacity=".9"><path d="M129 69l10 17-9 13M151 63l7 18-8 14M175 69l-5 17 12 12"/><path d="M134 193l-6 10m28-12 4 12m22-10 7 10"/></g>}
    {cat.slug === 'the-night-archivist' && <path d="M82 112 Q104 96 125 106 Q106 114 98 136Z" fill="#49372d"/>}
    {cat.slug === 'the-boop-sentinel' && <><path d="M92 118 Q112 94 137 112" fill="none" stroke="#737985" strokeWidth="6"/><path d="M162 112 Q186 95 207 118" fill="none" stroke="#737985" strokeWidth="6"/><path d="M140 35l10-19 10 19" fill="#f1d96a" stroke="#24211e" strokeWidth="3"/></>}
    <path d="M99 258 Q150 278 201 258" fill="none" stroke={cat.accent} strokeWidth="5" opacity=".5" />
  </svg>;
}
