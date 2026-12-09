# Copyright 2026 Sergii V. Bulavka
# SPDX-License-Identifier: Apache-2.0
"""JetBrains-style Problems tool window bound to real Zunyite compiler diagnostics.

The compiler tooling V1 analyzes the saved project; this view never pretends
to provide unsaved-buffer inspections, quick fixes or AI reviews.
"""

PROBLEMS_CSS = r"""
<style id="uyava-problems-style">
.workspace-mode .integrated-terminal.uyava-problems-active .uyava-terminal-dock-bar,
.workspace-mode .integrated-terminal.uyava-problems-active .uyava-debug-panel-bar{
 display:none!important
}
.workspace-mode .integrated-terminal.uyava-problems-active .terminal-console{
 padding:0!important;overflow:hidden!important;display:flex!important;
 min-width:0;min-height:0;background:#1c1d1f!important
}
.uyava-problems-window{display:flex;flex-direction:column;flex:1;min-height:0;min-width:0;color:#bbc0c8;font:13px -apple-system,BlinkMacSystemFont,sans-serif}
.uyava-problems-header{display:flex;align-items:center;gap:7px;min-height:36px;padding:0 8px 0 12px;border-bottom:1px solid #33363a;background:#242629;flex-shrink:0}
.uyava-problems-heading{font-size:13px;font-weight:650;color:#cdd0d5;margin-right:12px;white-space:nowrap}
.uyava-problems-tab{font:inherit;color:#babec4;background:transparent;border:1px solid transparent;padding:5px 10px;border-radius:5px;cursor:pointer;white-space:nowrap}
.uyava-problems-tab:hover{background:#393c41}
.uyava-problems-tab[aria-selected="true"]{background:#2c446e;color:#e2ebff;border-color:#3b5c96}
.uyava-problems-spacer{flex:1}
.uyava-problems-header-action,.uyava-problems-rail-button{border:0;background:transparent;color:#b3b7bc;border-radius:5px;font:inherit;cursor:pointer;display:grid;place-items:center}
.uyava-problems-header-action{width:27px;height:27px;font-size:18px}
.uyava-problems-header-action svg,.uyava-problems-rail-button svg{width:16px;height:16px;flex-shrink:0;pointer-events:none}
/* Default native V4 suppresses legacy SVG globally. These original, licensed
   JetBrains Problems actions are explicitly exempt, like Packages/Services. */
.workspace-mode.uyava-iconless .uyava-problems-header-action>svg,
.workspace-mode.uyava-iconless .uyava-problems-rail-button>svg,
.workspace-mode.uyava-iconless .uyava-problems-severity>svg{
 display:block!important;visibility:visible!important;opacity:1!important;
 width:16px!important;height:16px!important;min-width:16px!important;
 min-height:16px!important;max-width:16px!important;max-height:16px!important
}
.uyava-problems-header-action:hover,.uyava-problems-rail-button:hover{background:#3b3e42;color:#f3f3f3}
.uyava-problems-main{display:flex;flex:1;min-width:0;min-height:0}
.uyava-problems-rail{flex:0 0 36px;display:flex;flex-direction:column;gap:4px;padding:8px 4px;align-items:center}
.uyava-problems-rail-button{width:29px;height:29px;font-size:16px}
.uyava-problems-rail-button[aria-pressed="true"]{background:#354b71;color:#ddeaff}
.uyava-problems-rail-button:disabled{opacity:.38;cursor:not-allowed}
.uyava-problems-body{display:flex;flex:1;min-width:0;min-height:0;flex-direction:column}
.uyava-problems-status{font-size:11px;color:#899099;padding:5px 12px;border-bottom:1px solid #292b2f;flex:0 0 auto}
.uyava-problems-results{overflow:auto;flex:1;min-height:0;padding:5px 0}
.uyava-problems-empty{height:100%;display:flex;align-items:center;justify-content:center;text-align:center;color:#81858d;font-size:13px;padding:20px}
.uyava-problems-row{width:100%;border:0;background:transparent;color:#ced1d5;display:flex;align-items:baseline;gap:10px;text-align:left;font:inherit;cursor:pointer;padding:6px 12px}
.uyava-problems-row:hover{background:#2b2e33}
.uyava-problems-row[aria-selected="true"]{background:#33415b}
.uyava-problems-severity{font-size:12px;color:#e98a7c;flex:0 0 14px}
.uyava-problems-severity[data-level="warning"]{color:#d7af68}
.uyava-problems-severity svg{width:14px;height:14px;vertical-align:middle}
.uyava-problems-location{color:#8f9eb7;font-variant-numeric:tabular-nums;min-width:48px}
.uyava-problems-message{flex:1;overflow-wrap:anywhere}
.uyava-problems-code{color:#898c93;font-size:11px}
.uyava-problems-group{display:flex;align-items:center;gap:8px;color:#bec4cb;background:transparent;border:0;width:100%;font:inherit;font-weight:600;text-align:left;padding:7px 12px;cursor:pointer}
.uyava-problems-group:hover{background:#2d3035}
.uyava-problems-group .uyava-count{margin-left:auto;font-size:11px;color:#8e959f}
.uyava-problems-preview{flex:0 1 42%;min-width:0;border-top:1px solid #383b40;overflow:auto;background:#191b1e;padding:10px 12px}
.uyava-problems-preview pre{margin:7px 0 0;white-space:pre-wrap;word-break:break-word;color:#c8ced5;font:12px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace}
.uyava-problems-preview-note{font-size:11px;color:#9da5b1}
.uyava-problems-menu{position:absolute;z-index:6000;background:#303238;border:1px solid #4b4e56;box-shadow:0 7px 22px #0009;border-radius:6px;min-width:210px;padding:5px}
.uyava-problems-menu[hidden]{display:none}
.uyava-problems-menu button{display:block;width:100%;padding:7px 10px;color:#dde0e5;background:transparent;border:0;text-align:left;border-radius:4px;font:12px -apple-system,sans-serif;cursor:pointer}
.uyava-problems-menu button:hover{background:#405780}
.uyava-problems-menu button:disabled{opacity:.5;cursor:default}
.uyava-problems-menu button[aria-checked="true"]::before{content:"✓ ";color:#a9c1f8}
</style>
"""

PROBLEMS_JS = r"""
<script id="uyava-problems-controller">
(() => {
 'use strict';
 const icons=__UYAVA_PROBLEMS_ICONS__;
 const nativeIcon=key=>{
  const xml=icons[key];
  if(!xml)return null;
  const parsed=new DOMParser().parseFromString(xml,'image/svg+xml');
  if(parsed.documentElement.localName!=='svg'||parsed.querySelector('parsererror'))return null;
  const svg=document.importNode(parsed.documentElement,true);
  svg.setAttribute('aria-hidden','true');svg.setAttribute('focusable','false');
  return svg;
 };
 const host=document.querySelector('.workspace-mode .integrated-terminal');
 const panel=host?.querySelector('.terminal-console');
 if(!host||!panel||window.uyavaProblems)return;
 const root=document.createElement('section');
 root.className='uyava-problems-window';
 root.setAttribute('aria-label','Problems');
 const header=document.createElement('div');
 header.className='uyava-problems-header';
 const heading=document.createElement('span');heading.className='uyava-problems-heading';heading.textContent='Problems';
 const tabButtons=[];
 const tabs=['File','Project Errors','AI Self-Review'];
 let selectedTab='File',selected=null,previewVisible=false;
 let records=[],error='',loaded=false,loading=false,showWarnings=true,showErrors=true;
 let sortBySeverity=false,collapsed=new Set(),currentRows=[];
 const toolButton=(label,symbol,callback,cls='uyava-problems-header-action')=>{
  const b=document.createElement('button');b.type='button';b.className=cls;
  const iconName={
   'Refresh saved-project diagnostics':'general/refresh',
   'View Options':'general/inspections/inspectionsEye',
   'More Options':'general/moreVertical',
   'Hide Problems':'general/hide',
   'Quick fixes unavailable: compiler tooling V1 does not supply fix actions':'codeInsight/intentionBulbGrey',
   'Open Editor Preview':'general/editorPreview'
  }[label];
  const glyph=nativeIcon(iconName);
  if(glyph)b.appendChild(glyph);else b.textContent=symbol;
  b.title=label;b.setAttribute('aria-label',label);
  b.addEventListener('click',callback);return b;
 };
 const hideMenu=()=>{menu.hidden=true;};
 const getSource=()=>window.uyavaGetActiveSource?.()||null;
 const isActive=()=>window.uyavaTerminalDock?.state()?.tool==='PROBLEMS' &&
   window.uyavaTerminalDock?.state()?.scope==='other' &&
   !host.classList.contains('uyava-tool-window-collapsed');
 const selectTab=name=>{selectedTab=name;selected=null;hideMenu();render();};
 const headingTabs=()=>{
  for(const name of tabs){
   const button=document.createElement('button');button.type='button';
   button.className='uyava-problems-tab';button.textContent=name;button.setAttribute('role','tab');
   button.addEventListener('click',()=>selectTab(name));
   tabButtons.push(button);header.appendChild(button);
  }
 };
 header.appendChild(heading);headingTabs();
 const spacer=document.createElement('div');spacer.className='uyava-problems-spacer';header.appendChild(spacer);
 const refresh=toolButton('Refresh saved-project diagnostics','↻',()=>requestDiagnostics(true));
 const options=toolButton('More Options','⋮',()=>toggleMenu(options));
 const hide=toolButton('Hide Problems','−',()=>window.uyavaTerminalDock?.hide?.());
 header.append(refresh,options,hide);
 const main=document.createElement('div');main.className='uyava-problems-main';
 const rail=document.createElement('div');rail.className='uyava-problems-rail';rail.setAttribute('role','toolbar');
 const viewOptions=toolButton('View Options','◉',()=>toggleMenu(viewOptions),'uyava-problems-rail-button');
 const fixes=toolButton('Quick fixes unavailable: compiler tooling V1 does not supply fix actions','♢',()=>{},'uyava-problems-rail-button');
 fixes.disabled=true;
 const preview=toolButton('Open Editor Preview','▤',()=>{
  previewVisible=!previewVisible;render();
 },'uyava-problems-rail-button');
 rail.append(viewOptions,fixes,preview);
 const body=document.createElement('div');body.className='uyava-problems-body';
 const status=document.createElement('div');status.className='uyava-problems-status';
 const results=document.createElement('div');results.className='uyava-problems-results';
 results.setAttribute('role','listbox');results.setAttribute('aria-label','Problems list');
 const previewPane=document.createElement('div');previewPane.className='uyava-problems-preview';
 body.append(status,results,previewPane);main.append(rail,body);root.append(header,main);
 const menu=document.createElement('div');menu.className='uyava-problems-menu';
 menu.hidden=true;menu.setAttribute('role','menu');document.body.appendChild(menu);
 const menuAction=(title,onClick,checked=null,disabled=false)=>{
  const b=document.createElement('button');b.type='button';b.textContent=title;
  b.setAttribute('role',checked===null?'menuitem':'menuitemcheckbox');
  if(checked!==null)b.setAttribute('aria-checked',String(checked));
  b.disabled=disabled;b.addEventListener('click',()=>{hideMenu();onClick();});menu.appendChild(b);
 };
 const toggleMenu=target=>{
  if(!menu.hidden){hideMenu();return;}
  menu.replaceChildren();
  menuAction('Show errors',()=>{showErrors=!showErrors;render();},showErrors);
  menuAction('Show warnings',()=>{showWarnings=!showWarnings;render();},showWarnings);
  menuAction('Sort by severity',()=>{sortBySeverity=!sortBySeverity;render();},sortBySeverity);
  menuAction('Sort by file position',()=>{sortBySeverity=false;render();});
  menuAction('Refresh diagnostics',()=>requestDiagnostics(true));
  menuAction('Copy selected description',copySelected,null,!selected);
  menuAction('Jump to Source  F4',jumpSelected,null,!selected);
  menuAction('Show Quick Fixes (unavailable)',()=>{},null,true);
  const bounds=target.getBoundingClientRect();
  menu.style.left=Math.max(4,Math.min(innerWidth-225,bounds.left))+'px';
  menu.style.top=Math.min(innerHeight-215,bounds.bottom+4)+'px';
  menu.hidden=false;
 };
 document.addEventListener('pointerdown',e=>{
  if(!menu.hidden&&!menu.contains(e.target)&&e.target!==options&&e.target!==viewOptions)hideMenu();
 });
 window.addEventListener('resize',hideMenu);
 const severity=item=>{
  const value=String(item.severity||'').toLowerCase();
  if(value==='warning'||value==='weak_warning'||(!value&&/^W/i.test(item.code||'')))return 'warning';
  return 'error';
 };
 const normalize=raw=>{
  if(!raw||typeof raw!=='object')return null;
  const source=String(raw.source||'');
  if(!source||source.startsWith('/')||source.includes('..')||source.includes('\\'))return null;
  const line=Math.max(1,Number(raw.line)||1);
  const column=Math.max(1,Number(raw.column)||1);
  return {source,line,column,code:String(raw.code||''),message:String(raw.message||''),
   severity:severity(raw)};
 };
 const problemsForTab=()=>{
  const source=getSource();
  let list=records.filter(item=>selectedTab!=='File'||item.source===source);
  list=list.filter(item=>item.severity==='warning'?showWarnings:showErrors);
  if(sortBySeverity)list=list.slice().sort((a,b)=>
   (a.severity==='error'?0:1)-(b.severity==='error'?0:1)||
   a.source.localeCompare(b.source)||a.line-b.line||a.column-b.column);
  return list;
 };
 const problemKey=p=>p.source+':'+p.line+':'+p.column+':'+p.code+':'+p.message;
 const jump=item=>{
  if(!item)return;
  document.dispatchEvent(new CustomEvent('pynix:navigate',{
   detail:{source:item.source,line:item.line,column:item.column}
  }));
 };
 function jumpSelected(){jump(selected);}
 function copySelected(){
  if(!selected)return;
  const content=selected.source+':'+selected.line+':'+selected.column+' '+selected.message;
  if(navigator.clipboard?.writeText)navigator.clipboard.writeText(content).catch(()=>{});
  else{
   const input=document.createElement('textarea');input.value=content;
   document.body.appendChild(input);input.select();document.execCommand('copy');input.remove();
  }
 }
 const addRow=item=>{
  const row=document.createElement('button');row.type='button';
  row.className='uyava-problems-row';row.setAttribute('role','option');
  row.setAttribute('aria-selected',String(selected!==null&&problemKey(selected)===problemKey(item)));
  const level=document.createElement('span');level.className='uyava-problems-severity';
  level.dataset.level=item.severity;
  const levelIcon=nativeIcon(item.severity==='warning'?
   'general/inspections/inspectionsWarning':'general/inspections/inspectionsError');
  if(levelIcon)level.appendChild(levelIcon);
  else level.textContent=item.severity==='warning'?'▲':'●';
  const place=document.createElement('span');place.className='uyava-problems-location';
  place.textContent=item.line+':'+item.column;
  const message=document.createElement('span');message.className='uyava-problems-message';message.textContent=item.message;
  const code=document.createElement('span');code.className='uyava-problems-code';code.textContent=item.code;
  row.append(level,place,message,code);
  row.title=item.source+':'+item.line+':'+item.column+' — '+item.message;
  row.addEventListener('click',()=>{
   selected=item;
   // Keep this row in the DOM: F4, Enter, arrows and Cmd+C need keyboard focus.
   for(const button of results.querySelectorAll('.uyava-problems-row')){
    button.setAttribute('aria-selected',String(button===row));
   }
   renderPreview();
  });
  row.addEventListener('dblclick',()=>jump(item));
  row.addEventListener('keydown',e=>{
   if(e.key==='F4'||e.key==='Enter'){e.preventDefault();jump(item);}
   if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='c'){e.preventDefault();copySelected();}
   if(e.key==='ArrowDown'||e.key==='ArrowUp'){
    const items=[...results.querySelectorAll('.uyava-problems-row')];
    const index=items.indexOf(row),next=items[index+(e.key==='ArrowDown'?1:-1)];
    if(next){e.preventDefault();next.focus();next.click();}
   }
  });
  results.appendChild(row);
  return row;
 };
 const renderPreview=()=>{
  preview.setAttribute('aria-pressed',String(previewVisible));
  previewPane.hidden=!previewVisible;
  if(!previewVisible)return;
  previewPane.replaceChildren();
  const description=document.createElement('div');description.className='uyava-problems-preview-note';
  if(!selected){description.textContent='Select a problem to preview its source.';previewPane.append(description);return;}
  const source=window.uyavaGetProblemPreview?.(selected.source);
  description.textContent=selected.source+':'+selected.line+
   ' · Read-only preview (edit in main editor)'+(source?.dirty?' · Unsaved changes':'');
  previewPane.appendChild(description);
  const pre=document.createElement('pre');
  if(typeof source?.text!=='string'){
   pre.textContent='Source preview not loaded. Double-click the problem to open the file.';
  }else{
   const lines=source.text.split('\n');
   const start=Math.max(0,selected.line-4),end=Math.min(lines.length,selected.line+3);
   pre.textContent=lines.slice(start,end).map((text,i)=>
    String(start+i+1).padStart(4,' ')+(start+i+1===selected.line?' > ':'   ')+text).join('\n');
  }
  previewPane.append(pre);
 };
 const empty=message=>{
  const el=document.createElement('div');el.className='uyava-problems-empty';el.textContent=message;results.appendChild(el);
 };
 function render(){
  tabButtons.forEach((button,i)=>button.setAttribute('aria-selected',String(tabs[i]===selectedTab)));
  viewOptions.setAttribute('aria-pressed',String(!showErrors||!showWarnings||sortBySeverity));
  preview.setAttribute('aria-pressed',String(previewVisible));
  if(!isActive())return;
  if(!panel.contains(root))panel.replaceChildren(root);
  host.classList.add('uyava-problems-active');
  results.replaceChildren();
  const source=getSource(),list=selectedTab==='AI Self-Review'?[]:problemsForTab();
  currentRows=list;
  status.textContent=loading?'Checking saved project…':
   error?'Compiler diagnostics unavailable · '+error:
   !loaded?'Saved-project diagnostics have not run yet':
   (list.length+' shown / '+records.length+' project problems · saved source only');
  if(selectedTab==='AI Self-Review'){
   empty('AI Self-Review is not connected. No AI analysis results are available.');
  }else if(loading){
   empty('Analyzing saved project…');
  }else if(error){
   empty('Unable to analyze the project: '+error);
  }else if(!loaded){
   empty('Open Problems or refresh to analyze the saved project.');
  }else if(selectedTab==='File'&&!source){
   empty('No file open');
  }else if(!list.length){
   empty(selectedTab==='File'?'No problems in '+source:'No project problems'+
    ((!showWarnings||!showErrors)?' with the current filters':''));
  }else if(selectedTab==='Project Errors'){
   const groups=new Map();
   for(const item of list){
    if(!groups.has(item.source))groups.set(item.source,[]);
    groups.get(item.source).push(item);
   }
   for(const [name,items] of groups){
    const group=document.createElement('button');group.type='button';
    group.className='uyava-problems-group';
    group.textContent=(collapsed.has(name)?'▸ ':'▾ ')+name;
    const count=document.createElement('span');count.className='uyava-count';count.textContent=String(items.length);
    group.appendChild(count);group.setAttribute('aria-expanded',String(!collapsed.has(name)));
    group.addEventListener('click',()=>{if(collapsed.has(name))collapsed.delete(name);else collapsed.add(name);render();});
    results.appendChild(group);
    if(!collapsed.has(name))items.forEach(addRow);
   }
  }else list.forEach(addRow);
  renderPreview();
 }
 function requestDiagnostics(force=false){
  if(loading)return;
  if(loaded&&!force)return;
  const bridge=window.webkit?.messageHandlers?.uyavaDiagnostics;
  if(!bridge){
   error='Compiler diagnostics require the native Zunyite IDE on macOS.';
   loaded=true;render();return;
  }
  loading=true;error='';render();
  bridge.postMessage({scope:'project'});
 }
 const receiveDiagnostics=payload=>{
  loading=false;loaded=true;
  error=String(payload?.error||'');
  records=(Array.isArray(payload?.problems)?payload.problems:[]).slice(0,200)
   .map(normalize).filter(Boolean);
  if(selected&&!records.some(p=>problemKey(p)===problemKey(selected)))selected=null;
  render();
 };
 // Replace the legacy "print diagnostics into Terminal" handler: every
 // result now belongs to Problems even if Terminal/Run is currently active.
 window.uyavaLiveDiagnosticsResult=receiveDiagnostics;
 window.uyavaProblems={
  refresh:()=>requestDiagnostics(true),receiveDiagnostics,
  open:()=>window.uyavaTerminalDock?.showProblems?.(),
  toggle:()=>window.uyavaTerminalDock?.toggleProblems?.(),
  state:()=>({tab:selectedTab,loaded,loading,count:records.length,source:getSource()})
 };
 window.addEventListener('pynix:terminal-change',event=>{
  const detail=event.detail||{};
  const active=detail.scope==='other'&&detail.tool==='PROBLEMS'&&detail.visible;
  host.classList.toggle('uyava-problems-active',active);
  if(active){render();requestDiagnostics();}
  else hideMenu();
 });
 document.addEventListener('pynix:file-opened',()=>{if(isActive())render();});
 document.addEventListener('pynix:file-saved',()=>{if(isActive())requestDiagnostics(true);});
 host.addEventListener('keydown',event=>{
  if(!isActive()||!(event.altKey&&!event.metaKey&&!event.ctrlKey))return;
  if(event.key==='ArrowRight'||event.key==='ArrowLeft'){
   event.preventDefault();
   const index=tabs.indexOf(selectedTab);
   selectTab(tabs[(index+(event.key==='ArrowRight'?1:tabs.length-1))%tabs.length]);
  }
 });
})();
</script>
"""


def apply_problems_window(html_source: str) -> str:
    """Install Problems with verified licensed JetBrains toolbar artwork."""
    if "</body>" not in html_source:
        raise ValueError("Missing HTML body")
    if 'id="uyava-problems-controller"' in html_source:
        return html_source
    import json
    from .ide_icon_parity import BUNDLED_ICONS
    from .ide_jetbrains_icons import JetBrainsIconCatalog

    catalog = JetBrainsIconCatalog(BUNDLED_ICONS)
    icons = {
        name: icon for name in (
            "general/refresh", "general/moreVertical", "general/hide",
            "general/inspections/inspectionsEye", "codeInsight/intentionBulbGrey",
            "general/editorPreview", "general/inspections/inspectionsError",
            "general/inspections/inspectionsWarning",
        ) if (icon := catalog.svg(name, dark=True)) is not None
    }
    payload = json.dumps(icons, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    script = PROBLEMS_JS.replace("__UYAVA_PROBLEMS_ICONS__", payload)
    return html_source.replace("</body>", PROBLEMS_CSS + script + "</body>", 1)
