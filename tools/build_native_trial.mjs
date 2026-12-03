import fs from 'node:fs/promises';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';
const schema=JSON.parse(await fs.readFile(new URL('../skills/linkedin-network-builder/assets/workbook-schema.json',import.meta.url),'utf8'));
const output=new URL('../private/native-trial/',import.meta.url);
await fs.mkdir(output,{recursive:true});
const wb=Workbook.create();
for(const [name,headers] of Object.entries(schema.tabs)){
 const sheet=wb.worksheets.add(name);
 sheet.getRangeByIndexes(0,0,1,headers.length).values=[headers];
 const area=sheet.getRangeByIndexes(0,0,12,headers.length);
 area.format.font={name:'Helvetica Neue',size:10,color:'#202124'};
 area.format.verticalAlignment='center';
 area.format.wrapText=true;
 area.format.columnWidth=25;
 sheet.getRangeByIndexes(0,0,1,headers.length).format.fill='#F2F2F2';
 sheet.getRangeByIndexes(0,0,1,headers.length).format.font.bold=true;
 sheet.getRangeByIndexes(0,0,1,headers.length).format.rowHeight=34;
 sheet.freezePanes.freezeRows(1);
 sheet.showGridLines=false;
 for(let c=0;c<headers.length;c++){
  if(/text|excerpt|evidence|json|reason/.test(headers[c]))sheet.getRangeByIndexes(0,c,12,1).format.columnWidth=50;
  const values=schema.enums[name+'.'+headers[c]];
  if(values)sheet.getRangeByIndexes(1,c,100,1).dataValidation={rule:{type:'list',values}};
 }
 if(name==='Settings')sheet.getRangeByIndexes(1,0,Object.keys(schema.settings).length,3).values=Object.entries(schema.settings).map(([k,v])=>[k,v,'']);
}
wb.recalculate();
console.log((await wb.inspect({kind:'sheet',include:'id,name',maxChars:2500})).ndjson);
for(const name of Object.keys(schema.tabs)){
 const image=await wb.render({sheetName:name,range:name==='Settings'?'A1:C8':'A1:F4',scale:1,format:'png'});
 await fs.writeFile(new URL(name+'.png',output),new Uint8Array(await image.arrayBuffer()));
}
const file=await SpreadsheetFile.exportXlsx(wb);
await file.save(new URL('linkedin-workspace-trial.xlsx',output).pathname.replace(/^\/(.:\/)/,'$1'));
console.log('Native import source saved');
