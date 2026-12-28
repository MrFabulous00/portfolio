{
  const views=[...document.querySelectorAll('.view')], calm=matchMedia('(prefers-reduced-motion: reduce)');
  const list=views[0], pic=(v,id)=>v===list?list.querySelector(`.pic[data-p="${id}"]`):v.querySelector('.pic');
  let now=list;

  // 목록과 사례 사이를 오갈 때 같은 프로젝트 그림이 이어지도록 전환
  const go=()=>{
    const id=location.hash.slice(1);
    if(id==='contact') return document.getElementById('contact').scrollIntoView({behavior:calm.matches?'auto':'smooth'});
    const next=views.find(v=>v.id===id)||list, was=now;
    if(next===was){
      if(next===list&&(id==='work'||id==='career')) document.getElementById(id).scrollIntoView({behavior:calm.matches?'auto':'smooth'}); else scrollTo(0,0);
      return;
    }
    const project=next===list?was.id:next.id, from=was===list||next===list?pic(was,project):null, to=pic(next,project);
    const swap=()=>{
      if(from) from.style.viewTransitionName='';
      was.hidden=true; next.hidden=false; now=next;
      if(next===list&&was.id==='ax'&&id!=='work') document.getElementById('axb').scrollIntoView();
      else if(next===list&&id==='career') document.getElementById('career').scrollIntoView();
      else if(next===list&&id==='work') (to?to.closest('article'):document.getElementById('work')).scrollIntoView(); else scrollTo(0,0);
      if(from&&to) to.style.viewTransitionName='project';
    };
    if(!document.startViewTransition||calm.matches){swap();if(to) to.style.viewTransitionName='';return;}
    if(from) from.style.viewTransitionName='project';
    const t=document.startViewTransition(swap);
    t.ready.catch(()=>{});
    t.finished.finally(()=>{if(to) to.style.viewTransitionName='';});
  };
  addEventListener('hashchange',go);
  const first=views.find(v=>v.id===location.hash.slice(1));
  if(first&&first!==list){list.hidden=true;first.hidden=false;now=first;}

  // 사례 화면 위쪽의 차례를 누르면 해당 사례로 이동
  document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>document.getElementById(b.dataset.go).scrollIntoView({behavior:calm.matches?'auto':'smooth'})));

  // 그림을 눌러도 사례로 이동
  list.addEventListener('click',e=>{
    const p=e.target.closest('.pic');
    if(p&&p.dataset.p&&!e.target.closest('button')) location.hash=p.dataset.p;
  });

  // 이전과 지금의 차이를 한 칸씩 채워 보여주는 그림
  const timers=new WeakMap();
  const play=box=>{
    const set=(row,on,n)=>{row.querySelectorAll('i').forEach((x,i)=>x.classList.toggle('on',i<on));row.querySelector('.n').textContent=n;};
    const a=box.querySelector('.old'), b=box.querySelector('.new');
    const frames=k=>{ // 6단계 뒤 잠시 나갔다가 돌아옴
      const m=k<=6?k:Math.max(6,k-3);
      set(a,m,m);set(b,Math.min(m,9),Math.min(m,9));
      return m<15;};
    clearInterval(timers.get(box));
    let k=0; frames(0);
    timers.set(box,setInterval(()=>{if(!frames(++k)) clearInterval(timers.get(box));},190));
  };
  document.querySelectorAll('.again').forEach(x=>x.addEventListener('click',()=>play(x.closest('.demo'))));
  if(!calm.matches){
    const seen=new IntersectionObserver(es=>es.forEach(e=>{
      if(!e.isIntersecting) return;
      seen.unobserve(e.target);
      if(e.target.matches('.demo')) play(e.target); else e.target.classList.add('go');
    }),{threshold:.6});
    document.querySelectorAll('.demo,.shot').forEach(x=>seen.observe(x));
  }
}
