
/* ---------- SUBTITLE VO: per potongan kalimat, kata yang sedang diucapkan menyala kuning ----------
   Data SUBS dibuat dari vo.m4a (waktu tiap kata). Ditempatkan di atas area UI TikTok (bawah ±20%). */
{const subEl=$('#sub');let cur=-1,spans=[];
  APPLY.push(()=>{const t=tl.time();let c=-1;for(let i=0;i<SUBS.length;i++){if(t>=SUBS[i].t0&&t<SUBS[i].t1){c=i;break;}}
    if(c!==cur){cur=c;if(c<0){subEl.style.display='none';spans=[];}else{subEl.innerHTML='';spans=SUBS[c].w.map(([w],i)=>{const s=document.createElement('span');s.className='cw';s.textContent=w;subEl.appendChild(s);if(i<SUBS[c].w.length-1)subEl.appendChild(document.createTextNode(' '));return s;});subEl.style.display='block';}}
    if(c>=0){let k=-1;SUBS[c].w.forEach(([,wt],i)=>{if(t>=wt)k=i;});spans.forEach((s,i)=>s.classList.toggle('on',i===k));}});}
