import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';

export const i18nFolder=new URL('../i18n/',import.meta.url);
export const readCatalog=async lang=>JSON.parse(await readFile(new URL(`${lang}.json`,i18nFolder),'utf8'));

// Build expectations from the fixture's catalog without calling the page's translator.
export function fillCatalogText(text,...args){
 assert.equal(typeof text,'string','expected a catalog string');
 let i=0;
 return text.replace(/\{(\d*)\}/g,(_,d)=>args[d===''?i++:+d]);
}

export function catalogText(cat,key,...args){
 assert.equal(typeof cat[key],'string',`missing catalog string: ${key}`);
 return fillCatalogText(cat[key],...args);
}
