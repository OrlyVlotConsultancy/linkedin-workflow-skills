import fs from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';
const root=process.cwd();
const navy='#0B1C48', red='#D32F2F', paper='#FFFDF9';
const marks={
 'linkedin-network-builder':'<path d="M22 30h20M25 35l7 10M39 35l-7 10"/><circle cx="21" cy="28" r="7"/><circle cx="43" cy="28" r="7"/><circle cx="32" cy="48" r="7"/>',
 'linkedin-contact-researcher':'<circle cx="29" cy="29" r="15"/><path d="m40 40 14 14M22 25h10M22 32h7"/>',
 'linkedin-conversation-assistant':'<path d="M13 18h33v23H28l-9 7v-7h-6z"/><path d="M46 29h7v24H41l-7 5v-5h-5v-6"/><path d="M22 26h15M22 33h11"/>',
 'linkedin-feed-assistant':'<rect x="16" y="14" width="33" height="42" rx="4"/><path d="M23 23h18M23 31h18M23 39h10M23 47h14"/>',
};
for(const [slug,mark] of Object.entries(marks)){
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 80 80"><title>${slug.replaceAll('-',' ')}</title><rect width="80" height="80" rx="18" fill="${paper}"/><g transform="translate(0 6)" fill="none" stroke="${navy}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">${mark}</g><g transform="translate(54 7) scale(.075)"><path fill="${red}" d="M128 14C74 14 32 54 32 108C32 155 77 211 128 270C179 211 224 155 224 108C224 54 182 14 128 14Z"/><circle cx="128" cy="108" r="43" fill="${navy}"/></g></svg>`;
 const folder=path.join(root,'assets','journey',slug); await fs.mkdir(folder,{recursive:true});
 await fs.writeFile(path.join(folder,'journey-icon.svg'),svg);
 await sharp(Buffer.from(svg)).png().toFile(path.join(folder,'journey-icon.png'));
}
const small=await Promise.all(Object.keys(marks).map(async slug=>({input:await sharp(path.join(root,'assets','journey',slug,'journey-icon.png')).resize(128,128).toBuffer(),left:Object.keys(marks).indexOf(slug)*150+11,top:11})));
await sharp({create:{width:600,height:150,channels:4,background:'#E5E7EB'}}).composite(small).png().toFile(path.join(root,'private','journey-icons-preview.png'));
console.log('Created four Journey SVG/PNG icon pairs and private preview');
