# dùng: wk.py <rộng> <cao> <tiền tố ảnh hoặc -> url...   ; đo và chụp bằng WebKitGTK (nhân Safari)
import sys,json,gi
gi.require_version('Gtk','3.0'); gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,WebKit2 as W,GLib
w,h,pre=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; urls=sys.argv[4:]
JS='''(function(){document.querySelectorAll('img').forEach(function(i){i.loading='eager'});
return new Promise(function(ok){setTimeout(function(){var bad=[];
document.querySelectorAll('img,svg').forEach(function(i){var p=i.parentElement.getBoundingClientRect(),r=i.getBoundingClientRect(),cs=getComputedStyle(i);
 if(!r.width||i.closest('.thumb')&&getComputedStyle(i.closest('.thumb')).overflow!=='visible'||cs.position==='absolute'||cs.position==='fixed'||i.closest('svg')!==i&&i.tagName!=='IMG')return;
 if(r.left<p.left-2||r.right>p.right+2||r.top<p.top-2||r.bottom>p.bottom+2)bad.push((i.closest('[class]')||i).className.toString().slice(0,30)+' '+i.tagName+' '+[r.left-p.left,r.top-p.top,r.width,r.height,p.width,p.height].map(Math.round).join(','))});
var hong=[].filter.call(document.images,function(i){return i.complete&&!i.naturalWidth}).length;
/* chữ đè hình: tâm chữ tiêu đề nằm trong khung hình của thẻ */
var de=0;document.querySelectorAll('.art-card,.cond-card').forEach(function(c){var i=c.querySelector('img'),t=c.querySelector('.txt,b');if(i&&t){var q=i.closest('.thumb')||i,a=(getComputedStyle(q).overflow!=='visible'?q:i).getBoundingClientRect(),b=t.getBoundingClientRect();if(a.right>b.left+2&&a.left<b.right-2&&a.bottom>b.top+2&&a.top<b.bottom-2)de++}});
ok(JSON.stringify({tran:document.documentElement.scrollWidth-innerWidth,hinhlech:bad.length,vd:bad.slice(0,3),hong:hong,chuDeHinh:de,the:document.querySelectorAll('.art-card').length}))},900)})})()'''
win=Gtk.OffscreenWindow(); v=W.WebView(); v.set_size_request(w,h); win.set_default_size(w,h); win.add(v); win.show_all(); i=[0]
def nx():
    if i[0]>=len(urls): Gtk.main_quit(); return
    v.load_uri(urls[i[0]])
def snap(o,r):
    try: o.get_snapshot_finish(r).write_to_png(f'{pre}{i[0]}.png')
    except Exception as e: print('ảnh lỗi',e)
    i[0]+=1; nx()
def done(o,r):
    try: print(w,urls[i[0]].split('/',3)[3] or '/',o.call_async_javascript_function_finish(r).to_string(),flush=True)
    except Exception as e: print(w,urls[i[0]],'LỖI',e,flush=True)
    if pre!='-': v.get_snapshot(W.SnapshotRegion.FULL_DOCUMENT,W.SnapshotOptions.NONE,None,snap)
    else: i[0]+=1; nx()
def ch(o,e):
    if e==W.LoadEvent.FINISHED: v.call_async_javascript_function('return await '+JS,-1,None,None,None,None,done)
v.connect('load-changed',ch); nx(); Gtk.main()
