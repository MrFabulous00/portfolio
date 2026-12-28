"""index.html을 만듭니다. 글을 고칠 때는 이 파일을 수정하고 `python3 build.py`를 실행하세요."""
P=[
dict(id='hiparking',name='하이파킹 인천·김포공항 공식 발렛 서비스',when='2022.01 - 2024.11',desc='예약, 차량 인도, 보관까지 하루 2,000명 이상이 이용하는 서비스',stack='Nuxt.js · Node.js · Koa · Sequelize · MySQL',
 pic='<img src="hiparking.jpg" width="2400" height="1356" alt="김포공항 공식 주차대행 사이트의 PC 첫 화면과 휴대폰 예약 화면">',
 res=[('메시지 발송 성공률','87%','99.2%'),('차량관제 동기화율','90.5%','98.7%'),('차량번호 검색','850ms','95ms')],
 cases=[('분산 락으로 메시지 중복 발송 해결','서버 인스턴스 4개가 같은 배치를 동시에 실행해 메시지가 4번씩 발송됐고, 장애는 고객 민원으로만 알 수 있었습니다.',['Redis 분산 락으로 한 인스턴스만 배치를 실행하게 하고, 60초 TTL로 비정상 종료에 대비','실패한 SMS와 카카오톡은 실제 전송 여부를 확인하며 10분 주기로 자동 재발송','장애를 즉시·누적·연속 실패로 나눠 Slack으로 알림'],'메시지 발송 성공률을 87%에서 99.2%로 높였습니다.','<figure><div class="scroll"><img src="structure.png" width="1920" height="770" alt="인스턴스 4개 중 Redis 락을 얻은 하나만 SMS, 카카오톡, 공항 차량관제 배치를 실행하는 구조도"></div><figcaption>락별로 실행 인스턴스는 다를 수 있음</figcaption></figure>'),
 ('공항 차량관제 시스템 TCP 연동 안정화','연결 끊김을 감지하지 못하고 타임아웃도 없어 데이터가 유실됐고, 복구에 1.5~2시간이 걸렸습니다.',['요청마다 새로 연결하는 방식으로 바꾸고, 연결 10초와 응답 30초 타임아웃 적용','EUC-KR 인코딩과 Buffer 처리를 바로잡아 프로토콜 파싱 오류 해결','모든 전송 이력을 남기고, 최근 24시간의 실패 건을 10초 주기로 자동 재전송'],'TCP 동기화율을 90.5%에서 98.7%로 높였습니다.',''),
 ('차량번호 뒷자리 검색 속도 개선','뒷자리 검색은 인덱스를 쓰지 못해 50만 건을 모두 조회했고, 평균 850ms가 걸렸습니다.',['차량번호를 뒤집어 저장한 컬럼에 인덱스를 만들어, 뒷자리 검색에서도 인덱스를 활용','화면별 검색 조건에 맞춰 상태와 날짜를 묶은 복합 인덱스 설계','대시보드 통계는 서브쿼리 4개를 단일 쿼리로 통합'],'차량번호 검색을 850ms에서 95ms로, 대시보드 조회를 3.5초에서 0.8초로 단축했습니다.','')],
 links=[('김포공항 공식 발렛 서비스','https://gmp.turuvalet.co.kr/',''),('인천공항 주차 대행 서비스 이용객 400% 급증','https://news.heraldcorp.com/view.php?ud=20230821000702','헤럴드경제, 2023.08'),('투루 서비스 황금연휴 사전 예약 및 이용량 증가','https://www.segyebiz.com/newsView/20231013514797?OutUrl=naver','세계비즈, 2023.10'),('하이파킹, 김포국제공항 공식 주차대행 운영 계약','https://www.enewstoday.co.kr/news/articleView.html?idxno=1651018','이뉴스투데이, 2023.04')]),
dict(id='fount',name='파운트 로보어드바이저 자산관리 웹',when='2025.06 - 2025.12',desc='투자 성향에 맞춰 포트폴리오를 자동으로 관리해 주는 서비스',stack='Next.js · TypeScript · MUI · SWR · Zustand',pic='FOUNT',
 res=[('비대면 계좌개설','20분','15분'),('포트폴리오 화면 전환','0.5~1초','0.3초'),('평균 장애 감지','15분','2분')],
 cases=[('중단해도 이어서 하는 비대면 계좌개설','본인 확인부터 역이체 인증까지 평균 20분이 걸리는데, 중간에 이탈하면 처음부터 다시 시작해야 했습니다.',['9단계 절차를 상태 머신으로 관리하고 단계마다 서버에 저장해, 중단한 지점부터 재개하도록 구현','신분증 OCR로 이름·주민번호·주소를 자동 입력해 입력 시간을 3분 단축','비밀번호는 네이티브 앱의 보안 키패드에서 암호화해 전달하고, WebView는 원문에 접근하지 못하도록 분리'],'평균 소요 시간을 20분에서 15분으로 25% 줄였고, 금융감독원 보안 기준을 통과했습니다.',''),
 ('포트폴리오 화면 렌더링 최적화','금융 데이터가 실시간으로 갱신될 때 여러 컴포넌트가 함께 렌더링되어 화면 전환이 0.5~1초 지연됐습니다.',['변경이 적은 배너와 차트 컴포넌트에 React.memo를 적용해 불필요한 리렌더링 차단','큰 화면을 차트·카드·상태 영역으로 나눠 바뀐 부분만 갱신','전역 상태는 전체가 아니라 화면에 필요한 필드만 구독'],'화면 전환을 0.3초로 줄였고, 렌더링 횟수는 40% 감소했습니다.',''),
 ('장애를 먼저 알아채는 모니터링','운영 중 장애가 나도 개발팀이 바로 알 수 없었고, 성능을 개선할 근거 데이터도 없었습니다.',['Elastic APM으로 페이지 로딩과 API 응답 시간, 에러를 수집하고 에러 발생 시 즉시 알림','Firebase Analytics와 커스텀 이벤트로 계좌개설 단계별 이탈 지점 파악'],'평균 장애 감지 시간을 15분에서 2분으로 줄였고, 병목으로 찾은 특정 API의 응답 시간을 40% 개선했습니다.','')],links=[]),
dict(id='hana1q',name='하나은행 1Q 퇴직연금 로보어드바이저',when='2024.11 - 2025.12',desc='하나은행 앱 안에서 IRP를 일임 운용해 주는 웹뷰 서비스',stack='Next.js 14 · TypeScript · TanStack Query · Zustand',pic='HANA',
 res=[('상황별 뒤로가기 처리','','13가지'),('이어하기 후 계약 완료율','','90%'),('금융감독원 보안 심사','','1차 통과')],
 cases=[('은행 앱 안에서도 자연스러운 뒤로가기','하나은행 앱 안에서 열리는 웹 서비스라, 안드로이드 뒤로가기 버튼을 누르면 이전 화면으로 갈지 서비스를 닫고 은행 앱으로 돌아갈지 직접 정해야 했습니다. 서명을 마친 계약 화면처럼 되돌아가면 안 되는 곳도 있었습니다.',['하나은행 앱이 제공하는 뒤로가기 기능에 연결하는 공통 훅을 만들어 모든 화면에 적용','이전 화면과 현재 화면을 함께 기록해, 서비스를 닫아야 하는 상황 13가지를 구분','버튼을 누르는 순간의 최신 이동 기록을 읽도록 해, 화면이 바뀌어도 올바르게 동작','같은 기준을 화면 위쪽의 뒤로가기 버튼에도 맞춰 적용'],'서비스를 닫아야 하는 상황 13가지를 구분해, 끝난 단계로 되돌아가지 않고 은행 앱으로 돌아가게 했습니다.',''),
 ('이탈해도 이어지는 비대면 계약','회원가입부터 수수료 출금 등록까지 5단계를 거쳐야 해, 서명까지 마치고도 중간에 나가는 고객이 생길 수 있었습니다.',['서명한 계약을 서버에 저장하고, 다시 방문하면 진행 중인 계약을 찾아 이어하기를 안내하도록 팀에서 구성','계약 상태에 따라 계좌 등록, 주문대리인 등록처럼 남은 단계로 바로 이동','이어하기 화면의 계약 정보 오류와 이미 해지된 계약의 이동 흐름을 수정'],'중단 후 재방문한 사용자의 80%가 이어하기를 선택했고, 이어하기 후 완료율은 90%였습니다.',''),
 ('하나은행 로그인으로 바로 시작하는 서비스','하나은행 앱에 로그인한 고객이 다시 로그인하지 않고 들어와야 했습니다. 인증 결과가 잘못되면 가입부터 계좌 조회까지 모두 막히는 첫 관문입니다.',['인증 연동 코드를 다시 작성하고, 인증 결과 확인과 복호화를 서버에서 처리','회원 여부와 들어온 메뉴에 따라 가입, 계좌 조회, 투자 관리, 전략 상세로 나눠 연결','인증에 실패하면 은행이 보낸 사유를 보여주는 전용 화면 추가'],'은행 앱 로그인 한 번으로 가입과 조회까지 이어지게 했고, 서비스는 금융감독원 보안 심사를 1차에 통과했습니다.',''),
 ('구형 아이폰까지 열리는 금융 서비스','은행 고객은 오래된 휴대폰도 씁니다. 최신 문법으로 만든 코드가 그대로 나가면 구형 iPhone에서 화면이 열리지 않을 수 있었습니다.',['Babel과 폴리필을 적용해 지원 범위를 iOS 12까지 넓힘','빌드 설정이 닿지 않던 데이터 조회, 차트, PDF 라이브러리도 함께 변환','약관과 계약서 PDF는 구형 브라우저용 버전으로 바꿔 앱 안에서 바로 표시'],'2018년에 나온 iOS 12부터 지원하도록 범위를 넓혔습니다.','')],links=[])]

P+=[
dict(id='console',name='소프트캠프 Security365 관리센터',when='2025.12 - 현재',desc='기업 관리자가 사용자, 권한, 라이선스를 관리하는 보안 서비스 관리 화면',stack='Vue 3 · Vite · Pinia · Vuetify 3 · Playwright',pic='CONSOLE',
 res=[('단독으로 Vue 3 전환','','컴포넌트 217개'),('첫 화면 JavaScript 용량','','41% 감소'),('라이선스 자동 테스트','','97건')],
 cases=[('쓰던 화면 그대로 Vue 3로 전환','지원이 끝난 Vue 2로 만든 서비스였습니다. 페이지 26개와 컴포넌트 217개 규모라, 전환하면서 관리자가 쓰던 화면과 동작이 달라지지 않아야 했습니다.',['컴포넌트 217개를 혼자 Vue 3, Vuetify 3, Vite, Pinia로 옮기고, 기존 Vue 2 화면과 나란히 비교하며 동작을 맞춤','전환 뒤 첫 화면에서 받는 파일을 정리해 JavaScript를 41% 줄이고, 318KB짜리 아이콘 글꼴을 제거','다국어 문구를 실행 중에 불러오도록 분리','전환 뒤 정책 순서를 끌어 옮기면 원래대로 돌아가거나 중복으로 보이던 문제를 찾아 수정','남은 Vue 2 방식의 코드와 설정 이름은 다음 배포에서 따로 정리'],'컴포넌트 217개를 혼자 Vue 3로 전환하고, 첫 화면 JavaScript 용량을 41% 줄였습니다.',''),
 ('오류도 로그도 없이 멈추던 화면','Vue 3 전환 뒤 가끔 화면이 하얗게 멈췄습니다. 오류도 로그도 남지 않아 원인을 찾기 어려웠습니다.',['동료가 짚어 준 의심 지점 4곳이 모두 응답이 오지 않을 때의 처리가 빠진 같은 문제임을 확인','앱 시작, 화면 전환, API 요청에 대기 시간 제한을 두어 응답이 없어도 화면이 이어지게 수정','저장된 데이터가 손상되면 손상된 항목만 지우고 로그인은 유지'],'의심 지점 4곳을 하나의 원인으로 묶어 2026년 9월 버전에서 고쳤습니다.',''),
 ('제품 라이선스 호출 통합과 자동 검증','화면이 여러 제품의 서버를 직접 호출해 제품이 늘 때마다 챙길 주소와 예외가 늘었고, 실제 발급으로 이어져 자동 테스트도 어려웠습니다.',['라이선스 조회와 발급을 관리센터 백엔드를 거치도록 통일','요청 실패와 결과를 확인할 수 없는 경우를 나눠 안내','Playwright로 서버 응답을 대신 만들고, 준비하지 않은 호출은 막아 실제 서버로 요청이 나가지 않게 처리'],'제품 서버를 직접 호출하던 코드를 없애고, 발급 흐름 97건을 자동으로 검증합니다.','')],links=[]),
dict(id='noti',name='소프트캠프 Noti 알림 서비스',when='2026.10 - 현재',desc='보안 제품의 알림을 실시간 푸시, 메일, Teams로 전하는 서비스',stack='Go · WebSocket · RabbitMQ · Kubernetes · Microsoft Graph',pic='NOTI',
 res=[('동시 접속 부하 시험','','2만 세션'),('새 연동 대상 추가','개발과 배포','정의 등록'),('응답 지연 시 중복 전송 시험','3번','1번')],
 cases=[('동시 2만 접속을 견디는 실시간 알림','사용자가 하루 종일 접속해 있는 알림이라, 접속이 몰리거나 서버 일부가 멈춰도 알림이 이어져야 했습니다.',['Go WebSocket 서버와 RabbitMQ로, 어느 서버에 접속해도 알림을 받도록 팀에서 구성','팀에서 2만 세션 부하 시험과 장애 시험을 반복하며 메모리와 전송량 한도를 조정','운영 전환을 맡아 자동 확장 조건, 경보 24개, 배포 자료를 점검하고 개발 환경과 다른 점을 정리'],'목표였던 동시 2만 접속을 부하 시험으로 확인하고, 운영에 필요한 구성 자료를 전달했습니다.',''),
 ('우회 수법 12가지로 검증한 알림 전송','외부 메신저로 알림을 보내다 보면 요청이 사내망으로 향하거나, 응답이 늦을 때 같은 알림이 여러 번 갈 수 있습니다. 설계 초안에는 이런 경우의 처리가 정해져 있지 않았습니다.',['운영과 같은 CPU 한도(0.7코어)에서 응답 없는 요청 3,000건을 걸어 두고, 다른 요청의 95%가 1.6ms 안에 처리되는 것을 확인','주소 차단 방식 3가지를 우회 수법 12가지로 시험해, 모두 막아낸 방식을 제안','상대에게 이미 전달된 요청은 다시 보내지 않게 하면, 중복 전송이 3번에서 1번으로 줄어드는 것을 확인'],'추측 대신 시험 결과로 전송 방식을 제안했고, 사내망 호출 차단을 1차 개발에 반영했습니다.',''),
 ('배포 없이 늘리는 알림 채널','알림을 보낼 곳이 늘 때마다 새로 개발하고 배포하면, 고객사가 원하는 메신저에 빠르게 맞추기 어려웠습니다.',['선임이 작성한 설계를 검토하고, 실제 웹훅으로 시험해 정해지지 않은 항목을 정리','HTTP 기반 공통 채널을 만들어, 주소와 형식을 적은 연동 정의만 등록하면 새 대상으로 전송','회사 관리자가 직접 연동을 설정하고, 변경 이력이 남도록 전송·설정 API 13종 개발'],'API 13종을 개발해 새 연동 대상을 개발이나 배포 없이 추가할 수 있게 했고, 1차 개발을 마쳐 개발 환경에 반영했습니다.',''),
 ('제품이 달라도 같은 모양의 Teams 알림','문서 권한 요청, 결재, 파일 공유처럼 성격이 다른 알림을 Teams에서 보여줘야 했습니다. Teams 알림에는 서식을 넣을 수 없고, 화면으로 넘길 수 있는 값도 1,000바이트로 제한됩니다.',['제품은 서비스 이름, 제목, 메시지만 보내고, 표시 방식은 공통 정의 하나로 관리','알림을 누르면 열리는 화면도 하나로 통일하고, 필요한 값만 주소로 전달','회사마다 다른 값은 Teams 앱 ID 하나로 줄여 설정에 보관'],'시험 환경에서 서로 다른 알림 3종이 같은 형식으로 Teams에 도착하는 것을 확인했습니다.','')],links=[])]
import screens
# 사례마다 제목 아래에 크게 보여줄 대표 수치: (이전, 이후, 설명). cases와 같은 순서
STAT={
'hiparking':[('87%','99.2%','메시지 발송 성공률'),('90.5%','98.7%','차량관제 동기화율'),('850ms','95ms','차량번호 검색 시간')],
'fount':[('20분','15분','비대면 계좌개설 평균 시간'),('0.5~1초','0.3초','포트폴리오 화면 전환'),('15분','2분','평균 장애 감지 시간')],
'hana1q':[('','13가지','서비스를 닫을지 구분한 뒤로가기 상황'),('','90%','이어하기를 선택한 사용자의 계약 완료율'),('','4곳','로그인 한 번으로 이어지는 화면'),('','iOS 12','지원하는 가장 낮은 iPhone 버전')],
'console':[('','41%','줄인 첫 화면 JavaScript 용량'),('','4곳','하나의 원인으로 묶어 고친 멈춤 지점'),('','97건','제품 서버 없이 자동으로 검증하는 발급 흐름')],
'noti':[('','20,000','팀이 부하 시험으로 확인한 동시 접속'),('3번','1번','응답이 늦을 때 같은 알림이 전달된 횟수(시험)'),('','13종','직접 개발한 전송·설정 API'),('','3종','정의 하나로 같은 모양을 확인한 알림')]}
for p in P: assert len(STAT[p['id']])==len(p['cases']),p['id']
def stat(p,i):
    a,b,c=STAT[p['id']][i]
    return f'<p class="stat">{f"<span>{a} →</span> " if a else ""}<b>{b}</b><br>{c}</p>'
# 핵심 기술: (이름, 왜 썼는지)
TECH={
'console':[('Vue 3 전환','지원이 끝난 Vue 2에서 옮겨, 앞으로도 고치기 쉬운 기반을 만들었습니다.'),('초기 로딩 최적화','첫 화면에서 받는 JavaScript를 41% 줄이고 아이콘 글꼴을 없앴습니다.'),('Playwright','실제 제품 서버를 건드리지 않고 발급 흐름을 검증합니다.')],
'noti':[('Go','여러 채널로 알림을 보내는 백엔드를 개발하는 데 썼습니다.'),('WebSocket과 RabbitMQ','서버가 여러 대여도 접속한 사용자에게 바로 알림을 전합니다.'),('HTTP 공통 채널','연동 정의만 등록하면 새 메신저로 보낼 수 있게 합니다.')],
'hiparking':[('Redis','여러 서버가 같은 메시지를 중복 발송하지 않도록 락을 거는 데 썼습니다.'),('TCP 소켓 통신','공항 차량관제 시스템과 입출차 정보를 주고받는 데 썼습니다.'),('MySQL 검색 최적화','차량번호 뒷자리만으로도 빠르게 찾도록 저장 방식부터 바꿨습니다.')],
'fount':[('상태 머신','9단계 계좌개설을 중단한 곳부터 이어가도록 단계를 관리합니다.'),('React 렌더링 최적화','실시간으로 바뀌는 금융 데이터에도 화면이 느려지지 않게 합니다.'),('Elastic APM','장애를 고객보다 먼저 알아채고 느린 API를 찾아냅니다.')],
'hana1q':[('WebView 연동','은행 앱의 뒤로가기, 로그인, 창 닫기 기능을 웹 화면과 연결합니다.'),('Next.js 서버 컴포넌트','계약과 자산 정보를 서버에서 모아 화면에 전달합니다.'),('Babel과 폴리필','iOS 12를 쓰는 고객도 같은 서비스를 이용할 수 있게 합니다.')]}
def tech(p): return '<section class="tech"><h2>핵심 기술</h2><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in TECH[p['id']])+'</dl></section>'
def names(p): return '<ul class="names" aria-label="핵심 기술">'+''.join(f'<li>{a}</li>' for a,_ in TECH[p['id']])+'</ul>'
# 파운트, 하나은행의 실제 캡처가 준비되면 screens.shot(...)을 이미지로 바꾸면 됩니다.
HI='<div class="shot"><div class="pc"><img src="hiparking-pc.jpg" width="1920" height="1200" alt="김포공항 공식 주차대행 사이트의 PC 첫 화면"></div><div class="ph"><img src="hiparking-mobile.jpg" width="780" height="3700" alt="휴대폰 예약 화면"></div></div>'
def row(cls,label,n,on,total,unit): return f'<div class="row {cls}"><p><b>{label}</b><span><b class="n">{total}</b>{unit}</span></p><div class="dots">'+''.join(f'<i{" class=on" if i<on else ""}></i>' for i in range(n))+'</div></div>'
AGAIN='<button type="button" class="again">다시 보기</button>'
FOUNT='<div class="demo" data-demo="fount"><h3>6단계까지 마치고 나갔다 돌아오면</h3>'+row('old','이전: 처음부터 다시',15,15,15,'단계 진행')+row('new','지금: 이어서',15,9,9,'단계 진행')+f'<p class="cap">계좌개설 9단계 예시. 틈은 나갔다 온 시점</p>{AGAIN}</div>'
# 최근 재직한 회사와 최근 시작한 프로젝트부터
P.sort(key=lambda p:['noti','console','fount','hana1q','hiparking'].index(p['id']))
for p in P:
    demo={'fount':FOUNT}.get(p['id'])
    if demo: p['cases'][0]=(*p['cases'][0][:4],f'<figure>{demo}</figure>')
NOTE2='<p class="note">업무 내용을 바탕으로 만든 예시 화면입니다. 실제 제품 화면이 아니며 이름과 내용은 가상입니다.</p>'
NOTE='<p class="note">사례 내용을 바탕으로 재구성한 예시 화면입니다. 이름과 금액은 가상입니다.</p>'
for p in P:
    p['note']='' if p['id']=='hiparking' else NOTE2 if p['id'] in ('console','noti') else NOTE
    p['pic']={'FOUNT':screens.shot(screens.fount),'HANA':screens.shot(screens.hana),'CONSOLE':screens.console,'NOTI':screens.noti}.get(p['pic'],HI)
def res(p): return '<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b+" → " if b else ""}<b>{c}</b></dd></div>' for a,b,c in p['res'])+'</dl>'
def work(p): return f'<article class="{p["id"]}"><div class="pic" data-p="{p["id"]}">{p["pic"]}</div>{p["note"]}<div class="meta"><div><h2><a href="#{p["id"]}">{p["name"]}</a></h2><p>{p["desc"]}</p>{names(p)}<p class="s">{p["when"]}<br>{p["stack"]}</p></div>{res(p)}</div><a class="more" href="#{p["id"]}">사례 자세히 보기</a></article>'
def case(i,p):
    n=P[(i+1)%len(P)]
    c=''.join(f'<section class="case"><div><h2>{t}</h2>{stat(p,k)}</div><div><h3>문제</h3><p>{q}</p><h3>해결</h3><ul>{"".join(f"<li>{x}</li>" for x in s)}</ul><h3>결과</h3><p class="r">{r}</p></div>{f}</section>' for k,(t,q,s,r,f) in enumerate(p['cases']))
    l='<section class="case"><h2>서비스와 관련 기사</h2><div><ul>'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a>{" ("+w+")" if w else ""}</li>' for t,u,w in p['links'])+'</ul></div></section>' if p['links'] else ''
    return f'<main id="{p["id"]}" class="view {p["id"]}" hidden><a class="more" href="#work">← 프로젝트 목록</a><h1 class="t">{p["name"]}</h1><div class="meta top"><div><p>{p["desc"]}</p><p class="s">{p["when"]}<br>{p["stack"]}</p></div>{res(p)}</div><div class="pic">{p["pic"]}</div>{p["note"]}{tech(p)}{c}{l}<a class="next" href="#{n["id"]}"><span>다음 프로젝트</span>{n["name"]}</a></main>'
# AX: 프로젝트와 별개로, AI와 자동화로 일하는 방식을 바꾼 일. (제목, 수치, 수치 설명, 문제, [해결], 결과)
AXT='개발 과정에 넣은 AI'
AXP='전사 AI TFT 1기로 활동했습니다. 테스트 실패를 고치는 봇을 만들어 실제 빌드에 썼고, AI로 개발할 때는 계획부터 검증합니다.'
BOT=[('감지','10분마다 Jenkins를 확인해 새로 실패한 빌드만 고름'),('분석','같은 폴더의 다른 테스트와 비교하고, 원인을 두 번 따로 찾아 맞춰 봄'),('판단','테스트 코드 문제인지, 사람이 봐야 할 문제인지 구분'),('수정','고쳐서 커밋하고 빌드를 다시 실행'),('보고','통과한 빌드와 커밋을 Teams로 알림')]
LOG=[('화면 테스트 2건','화면이 다 뜨기 전에 누르고, 닫히지 않은 다른 창까지 함께 기다림','첫 수정으로 통과'),('백업 복원 테스트 1건','복원할 항목이 화면에 나오기 전에 버튼을 찾음','두 번째 수정에서 통과'),('로그인 실패로 149건 건너뜀','실행 환경에 계정 설정이 빠짐','고치지 않고 담당자에게 알림')]
MSG='<div class="msgs"><div class="msg bad"><p class="s">8월 28일 15:46</p><h3>실패 감지, 자동 수정 진행 중</h3><p>134개 통과, 2개 실패</p><p><b>원인</b> 설정 화면이 뜨기 전에 스위치를 누름. 앱 오류가 아니라 테스트의 대기 시점 문제</p><p><b>수정</b> 같은 폴더의 다른 테스트처럼, 화면이 보인 뒤에 누르도록 변경</p></div><div class="msg good"><p class="s">8월 28일 17:15</p><h3>수정 완료</h3><p>다시 실행한 빌드 성공</p><p>고친 테스트 2개, 첫 번째 시도</p></div></div><p class="note">실제 Teams 알림의 내용을 줄여 다시 그린 예시입니다.</p>'
def sec(t,n,d,q,l,e,extra=''): return f'<section class="case"><div><h2>{t}</h2><p class="stat"><b>{n}</b><br>{d}</p></div><div><h3>문제</h3><p>{q}</p><h3>해결</h3><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul><h3>결과</h3><p class="r">{e}</p></div>{extra}</section>'
FLOW='<figure><h3>봇이 일하는 순서</h3><ol class="flow">'+''.join(f'<li><b>{x}</b>{y}</li>' for x,y in BOT)+'</ol></figure>'
TAB='<figure><h3>실제로 처리한 실패</h3><div class="log"><table><thead><tr><th>실패</th><th>봇이 찾은 원인</th><th>처리 결과</th></tr></thead><tbody>'+''.join(f'<tr><th>{x}</th><td>{y}</td><td><b>{z}</b></td></tr>' for x,y,z in LOG)+'</tbody></table></div></figure>'
C1=sec('실패한 테스트를 스스로 고치는 봇','89분','테스트 2건의 실패를 알린 뒤, 사람 손 없이 고쳐 빌드가 통과하기까지','자동 테스트 150여 건 중 하나라도 실패하면, 결과 화면을 열어 원인을 찾고 테스트를 고친 뒤 빌드를 다시 돌려야 했습니다.',['처음에는 원인과 수정안을 알리고, 담당자가 수락해야만 고치도록 설계','실제 실패로 확인한 뒤, 테스트 코드 문제는 수락 없이 바로 고치도록 범위를 넓힘','비밀번호나 빌드 설정이 필요한 문제는 고치지 않고 사람에게 넘김'],'테스트 3건을 고쳐 모두 통과시켰습니다. 149건이 한꺼번에 건너뛰어진 날에는 실행 환경의 설정 누락을 찾아내고, 코드는 건드리지 않았습니다.',FLOW+TAB)
C2=sec('계획부터 검증하는 AI 개발','20건','코드를 쓰기 전에 개발 계획서에서 찾은 고칠 점','AI는 계획이 틀려도 그대로 구현합니다. 실제 코드와 어긋난 계획은 구현이 끝난 뒤에야 드러나기 쉽습니다.',['팀이 만든 하네스 MCP로, AI가 부서의 개발 절차와 금지 사항을 먼저 읽고 작업','Noti 새 알림 채널의 계획서를 구현 전에 실제 코드, 개발 서버 동작과 대조','구현 뒤에는 작성 과정을 모르는 새 AI 세션에 코드 리뷰를 맡김'],'실제 동작과 다른 곳 8건, 문서 안에서 어긋난 곳 12건을 구현 전에 찾았습니다. 이후 이 채널을 넓힐 때는 자동 테스트 990개를 모두 통과했습니다.')
C3='<section class="case"><div><h2>동료들과 나눈 도구</h2></div><div class="tools"><div><h3>릴리즈 노트 초안 스킬</h3><p>개발 기간의 커밋을 읽고 기존 문서 형식으로 초안을 쓰는 AI 스킬입니다. 전사 스킬 저장소에 올렸고, 동료가 이를 바탕으로 Azure DevOps 연동 버전을 만들었습니다. 써 본 3명의 평가는 5점 만점에 4.7점입니다.</p></div><div><h3>빌드 대기 알림</h3><p>배포일에 빌드가 30개씩 밀려 1시간 넘게 기다린 일을 계기로 만든 스크립트입니다. 내 빌드의 순번, 예상 시간, 성공 여부를 팝업으로 알려 줍니다. 5분이면 설치할 수 있게 안내와 함께 공유했습니다.</p></div></div></section>'
AXB=f'<section class="ax axb" id="axb"><h2><span>AX</span>{AXT}</h2><p>{AXP}</p><div class="axg"><div class="main"><b>89분</b><strong>실패한 테스트를 스스로 고치는 봇</strong><p>테스트 2건의 실패를 알린 뒤, 사람 손 없이 고쳐 빌드가 통과하기까지</p><ol>'+''.join(f'<li>{x}</li>' for x,_ in BOT)+'</ol></div><div class="sub"><b>20건</b><strong>계획부터 검증하는 AI 개발</strong><p>코드를 쓰기 전에 개발 계획서에서 찾은 고칠 점</p></div></div><a class="more" href="#ax">AX 사례 자세히 보기</a></section>'
AXV=f'<main id="ax" class="view ax" hidden><a class="more" href="#home">← 첫 화면</a><h1 class="t"><span>AX</span>{AXT}</h1><p class="lead">{AXP}</p>{MSG}{C1}{C2}{C3}<a class="next" href="#work"><span>이어서</span>프로젝트 보기</a></main>'
CSS=open('style.css',encoding='utf-8').read()
html=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>권영균 포트폴리오</title>
<meta name="claude:search" content="개발자 권영균의 개인 포트폴리오 웹사이트. 제목과 소개로 시작해 보안 서비스 관리센터, 알림 서비스, 로보어드바이저, 퇴직연금, 공항 발렛 프로젝트를 실제 화면과 움직이는 그림, 이전·이후 수치로 보여주고, AI와 자동화로 일하는 방식을 바꾼 AX 사례를 따로 모았으며, 각 프로젝트의 문제, 해결, 결과를 상세 화면에서 읽을 수 있습니다.">
<meta name="description" content="공감을 코드로 구현하는 개발자 권영균의 포트폴리오">
<style>
{CSS}</style></head><body><div class="x">
<header><a href="#home">권영균</a><nav><a href="#ax">AX</a><a href="#work">Projects</a><a href="https://github.com/MrFabulous00" target="_blank" rel="noopener">GitHub</a><a href="#contact">Email</a></nav></header>
<main id="home" class="view"><div class="hero"><h1>공감을 코드로 구현하는<br>개발자 권영균입니다</h1><div class="me"><img src="profile.jpg" width="496" height="636" alt="권영균 프로필 사진"><div><p>소비자학을 전공해서, 기능을 만들기 전에 사용자가 어디서 불편해하는지부터 봅니다.</p><p>휴맥스모빌리티에서 인천·김포공항 발렛 서비스를 3년간 풀스택으로 개발하고 운영했습니다. 파운트에서는 하나은행 1Q 퇴직연금과 로보어드바이저 자산관리 서비스의 화면을 만들었습니다. 지금은 보안 기업 소프트캠프에서 관리센터와 알림 서비스를 개발합니다.</p></div></div></div>
<ul class="big"><li><a href="#console"><b>217개</b>컴포넌트를 혼자 Vue 3로 <br>전환한 보안 관리센터</a></li><li><a href="#hiparking"><b>2,000명+</b>하루에 이용하는 <br>공항 공식 발렛 서비스</a></li><li><a href="#hana1q"><b>90%</b>이어하기 후 계약 완료율 <br>하나은행 퇴직연금 서비스</a></li></ul>
{AXB}
<div id="work">{''.join(map(work,P))}</div>
<div class="info"><section><h2>Work History</h2><p><b>소프트캠프</b> <span class="s">2025.12 - 현재</span><br>Security365 관리센터와 Noti 알림 서비스 개발</p><p><b>파운트(Fount)</b> <span class="s">2024.11 - 2025.12</span><br>로보어드바이저 자산관리 서비스와 하나은행 1Q 퇴직연금 웹뷰 개발</p><p><b>휴맥스모빌리티</b> <span class="s">2021.11 - 2024.11</span><br>인천·김포공항 공식 발렛 서비스 개발. 일일 이용객 300명 → 2,000명 이상</p></section><section><h2>Skills</h2><p><b>Frontend</b> Next.js(React), Vue 3, Nuxt.js, TypeScript</p><p><b>Backend</b> Node.js, Koa, Sequelize, MySQL, Go</p><p><b>협업</b> Git, Jira, Confluence, Figma</p></section><section><h2>Education & Certificate</h2><p>인하대학교 소비자학과 졸업 (2021.02)</p><p>정보처리기사 (2024.12)</p><p>TOEIC Speaking and Writing IM</p><p>새싹(SeSAC) SW 개발자 모의 멘토링 <span style="white-space:nowrap">(2024.12 -)</span></p></section></div></main>
{''.join(case(i,p) for i,p in enumerate(P))}{AXV}
<footer id="contact"><a href="mailto:dudrbs10400@gmail.com">dudrbs10400@gmail.com</a><a href="https://github.com/MrFabulous00" target="_blank" rel="noopener">github.com/MrFabulous00</a></footer></div>
<script>\n{open('main.js',encoding='utf-8').read()}</script></body></html>'''
open('index.html','w',encoding='utf-8').write(html)
