"""파운트·하나은행 화면. 사례 내용을 바탕으로 재구성한 예시이며 이름과 금액은 모두 가상입니다."""
def bar(t): return f'<div class="st"><b>9:41</b><span></span></div><div class="ab"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg><b>{t}</b></div>'
def phone(cls,title,body,cta,label,sub=''): return f'<div class="ph {cls}" role="img" aria-label="{label}"><div class="ui" aria-hidden="true">{bar(title)}<div class="bd">{body}</div><div class="ct">{sub}<div class="bt">{cta}</div></div></div></div>'
def prog(n,of=9): return f'<div class="pg"><i style="width:{n/of*100:.1f}%"></i></div><small><b class="k">{n}</b> / {of} 단계</small>'
OK='<svg class="ok" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11"/><path d="M7 12.5l3.4 3.4L17 9"/></svg>'
def alloc(rows): return '<div class="al">'+''.join(f'<i style="flex:{v};opacity:{o}"></i>' for _,v,o in rows)+'</div>'+''.join(f'<div class="li"><span><em style="opacity:{o}"></em>{n}</span><b>{v}%</b></div>' for n,v,o in rows)
fount=[
 phone('l','정보 확인','<h5>신분증에서 읽은<br>정보가 맞나요?</h5><div class="id"><div><u></u><u></u><u></u></div><s></s></div><label>이름<p>홍길동</p></label><label>주민등록번호<p>900101-1●●●●●●</p></label><label>주소<p>서울특별시 중구 예시로 10</p></label>','맞아요','신분증 자동 입력 확인 화면 예시'),
 phone('c','계좌개설',prog(6)+f'<h5>이어서 진행할까요?</h5><p class="g">지난번에 6단계까지 저장했어요.</p><div class="bx"><div class="li"><span>{OK}본인 확인</span><small>완료</small></div><div class="li"><span>{OK}신분증 확인</span><small>완료</small></div><div class="li"><span>{OK}정보 입력</span><small>완료</small></div><div class="li"><span><q></q>역이체 인증</span><small>남음</small></div></div>','이어서 하기','비대면 계좌개설 이어하기 화면 예시','<div class="b2">처음부터 다시</div>'),
 phone('r','포트폴리오','<small>총 평가금액</small><h4>12,480,000원</h4><p class="k"><b>+387,000원 (3.2%)</b></p><svg class="ch" viewBox="0 0 340 120"><path class="fill" d="M0 96C30 90 45 98 70 84S115 80 140 66s50 6 75-12 45 4 70-18 35-6 55-22V120H0z"/><path class="ln" pathLength="1" d="M0 96C30 90 45 98 70 84S115 80 140 66s50 6 75-12 45 4 70-18 35-6 55-22"/></svg><h6>자산 구성</h6>'+alloc([('주식',45,1),('채권',35,.65),('대체투자',12,.4),('현금',8,.2)]),'추가 투자','로보어드바이저 포트폴리오 화면 예시')]
hana=[
 phone('l','약관 확인','<h5>투자일임계약<br>약관을 확인해 주세요</h5><div class="pdf"><b>투자일임계약 약관</b>'+''.join(f'<u style="width:{w}%"></u>' for w in (100,94,98,60,0,100,90,96,100,72,0,97,100,55))+'</div><small>앱 안에서 바로 볼 수 있어요</small>','동의하고 계속','약관 확인 화면 예시'),
 phone('c','퇴직연금 IRP','<div class="cd"><small>평가금액</small><h4>28,350,000원</h4><div class="li"><span>납입원금</span><b>27,000,000원</b></div><div class="li"><span>수익률</span><b class="k">+5.0%</b></div></div><h6>로보어드바이저 운용 현황</h6>'+alloc([('해외주식',38,1),('국내채권',30,.65),('해외채권',20,.4),('예금',12,.2)])+'<div class="bx row1"><b>12월 투자 리포트</b><small>보기</small></div>','운용 내역 보기','IRP 계좌 현황 화면 예시'),
 phone('r','전자서명',prog(4,5)+'<h5>아래 칸에<br>서명해 주세요</h5><div class="sg"><svg viewBox="0 0 300 170"><path pathLength="1" d="M40 108C62 60 88 34 98 44S70 122 84 124s34-52 46-50-14 44-2 46 26-40 38-38-10 36 4 36 24-34 36-32-6 32 8 30 30-22 48-30M60 142c60-12 130-16 196-14"/></svg></div><p class="g">이름이 잘 보이게 적어 주세요.</p>','서명 완료','전자서명 화면 예시','<div class="b2">다시 쓰기</div>')]
def shot(p): return '<div class="shot apps">'+''.join(p)+'</div>'
# 소프트캠프: 실제 제품을 본뜨지 않은 일반적인 관리 화면 예시
def tr(n,d,t,s,c=''): return f'<tr><td>{n}</td><td>{d}</td><td>{t}</td><td><em class="{c}">{s}</em></td></tr>'
def nt(t,b,w,new=False): return f'<li class="{"new" if new else ""}"><b>{t}</b><p>{b}</p><small>{w}</small></li>'
def bell(n): return f'<div class="bell"><svg viewBox="0 0 24 24"><path d="M6 17V11a6 6 0 0112 0v6l1.5 2h-15zM10 21h4"/></svg><i>{n}</i></div>'
def win(cls,label,brand,menu,cur,title,search,btn,head,rows,extra=''):
    nav=''.join(f'<span class="{"cur" if m==cur else ""}">{m}</span>' for m in menu)
    return f'<div class="shot adm {cls}"><div class="pc" role="img" aria-label="{label}"><div class="con" aria-hidden="true"><nav><b>{brand}</b>{nav}</nav><div class="mn"><header><h4>{title}</h4>{bell(2)}</header><div class="tl"><div class="se">{search}</div><div class="bn">{btn}</div></div><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+f'</tr></thead><tbody>{rows}</tbody></table></div></div></div>{extra}</div>'
console=win('one','관리센터 전체 제품 화면 예시','관리센터',('전체 제품','사용자','그룹','정책','라이선스','로그','설정'),'전체 제품','전체 제품','제품 검색','라이선스 발급',('제품','사용자','라이선스','상태'),
 tr('문서 암호화', '320명', '320 / 400', '정상')+tr('보안 웹 접속', '280명', '280 / 300', '정상')+tr('클라우드 문서함', '195명', '195 / 200', '곧 소진', 'w')+tr('계정 인증', '320명', '320 / 400', '정상')+tr('메일 보안', '150명', '150 / 200', '정상')+tr('파일 무해화', '90명', '90 / 150', '정상')+tr('문서 이력 추적', '60명', '60 / 100', '정상')+tr('개인정보 검사', '120명', '120 / 150', '정상'))
monitor=win('one','시스템 모니터링 화면 예시','관리센터',('전체 제품','사용자','그룹','정책','라이선스','시스템','설정'),'시스템','시스템 모니터링','서버 검색','알림 설정',('서버','CPU','저장 공간','상태'),
 tr('서버 1','32%','420 / 1,000GB','정상')+tr('서버 2','41%','510 / 1,000GB','정상')+tr('서버 3','28%','910 / 1,000GB','주의','w')+tr('데이터베이스','37%','640 / 2,000GB','정상')+tr('메시지 큐','12%','80 / 500GB','정상'))
noti=win('two','알림 연동 설정 화면과 도착한 알림 예시','알림 서비스',('보낸 알림','연동 대상','변경 이력','설정'),'연동 대상','연동 대상','연동 대상 검색','연동 추가',('이름','방식','받는 사람','상태'),
 tr('메일','기본 채널','전체','사용 중')+tr('Teams','연동 정의','전체','사용 중')+tr('사내 메신저','연동 정의','영업팀','시험 중','w')+tr('업무 시스템','연동 정의','개발팀','사용 중')+tr('고객 지원','연동 정의','지원팀','사용 중')+tr('점검 안내','기본 채널','관리자','사용 중'),
 '<div class="nts" aria-hidden="true"><div class="con"><h4>알림</h4><ul>'+nt('[문서보안] 열람 권한 요청','이도윤 님이 문서 열람을 요청했어요.','방금',True)+nt('[전자결재] 결재 요청','지출 결의서 결재를 기다리고 있어요.','10분 전',True)+nt('[파일 공유] 새 파일','박서연 님이 파일을 공유했어요.','어제')+'</ul></div></div>')
