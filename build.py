"""index.html을 만듭니다. 글을 고칠 때는 이 파일을 수정하고 `python3 build.py`를 실행하세요."""
# 관리센터 사례에 넣는 그림
import screens
RT='<figure class="wide"><h3>역할에 따라 달라지는 제품 메뉴 권한</h3><div class="log"><table><thead><tr><th>관리센터 역할</th><th>제품 메뉴에서 할 수 있는 일</th></tr></thead><tbody>'+''.join(f'<tr><th>{x}</th><td>{y}</td></tr>' for x,y in [('최고 관리자','모든 메뉴 조회와 수정'),('편집 관리자','모든 메뉴 조회와 수정'),('조회 관리자','모든 메뉴 조회만'),('로그 조회 관리자','로그 메뉴 조회만. 나머지 메뉴는 숨김')])+'</tbody></table></div></figure>'
MF=f'<figure class="wide"><h3>시스템 모니터링 화면 예시</h3><div class="pic">{screens.monitor}</div><p class="note">이름과 수치는 가상으로 만든 예시입니다.</p></figure>'
P=[
dict(id='hiparking',name='하이파킹 인천·김포공항 공식 발렛 서비스',when='2022.01 - 2024.11',desc='예약, 차량 인도, 보관까지 하루 2,000명 이상이 이용하는 서비스',stack='Nuxt.js · Node.js · Koa · Sequelize · MySQL',
 pic='<img src="hiparking.jpg" width="2400" height="1356" alt="김포공항 공식 주차대행 사이트의 PC 첫 화면과 휴대폰 예약 화면">',
 cases=[('분산 락과 재발송으로 메시지 발송 안정화','서버 인스턴스 4개가 같은 배치를 동시에 실행해 메시지가 4번씩 발송됐고, 장애 발생은 고객 민원으로만 알 수 있었습니다.',['Redis 분산 락으로 인스턴스 하나만 배치를 실행하게 하고, 60초 TTL로 비정상 종료에 대비','실패한 SMS와 카카오톡 메시지는 실제 전송 여부를 확인하며 10분마다 자동 재발송','장애를 즉시·누적·연속 실패로 분류해 Slack으로 알림'],'메시지 발송 성공률을 87%에서 99.2%로 높였습니다.','<figure><div class="scroll"><img src="structure.png" width="1920" height="770" alt="인스턴스 4개 중 Redis 락을 얻은 하나만 SMS, 카카오톡, 공항 차량관제 배치를 실행하는 구조도"></div><figcaption>락마다 실행하는 인스턴스는 다를 수 있습니다.</figcaption></figure>'),
 ('공항 차량관제 시스템 TCP 연동 안정화','연결 끊김을 감지하지 못하고 타임아웃도 없어 데이터가 유실됐고, 복구에 1.5~2시간이 걸렸습니다.',['요청마다 새로 연결하는 방식으로 바꾸고, 연결 10초와 응답 30초 타임아웃 적용','EUC-KR 인코딩과 Buffer 처리를 바로잡아 프로토콜 파싱 오류 해결','모든 전송 이력을 기록하고, 최근 24시간의 실패 건을 10초마다 자동 재전송'],'차량관제 동기화율을 90.5%에서 98.7%로 높였습니다.',''),
 ('차량번호 뒷자리 검색 속도 개선','뒷자리 검색은 인덱스를 쓰지 못해 50만 건을 풀 스캔했고, 평균 850ms가 걸렸습니다.',['차량번호를 뒤집은 값을 별도 컬럼에 저장하고 인덱스를 만들어, 뒷자리로도 빠르게 검색','화면별 검색 조건에 맞춰 상태와 날짜를 묶은 복합 인덱스 설계','대시보드 통계는 서브쿼리 4개를 단일 쿼리로 통합'],'차량번호 검색을 850ms에서 95ms로, 대시보드 조회를 3.5초에서 0.8초로 단축했습니다.','')],
 links=[('김포공항 공식 발렛 서비스','https://gmp.turuvalet.co.kr/',''),('인천공항 주차 대행 서비스 이용객 400% 급증','https://news.heraldcorp.com/view.php?ud=20230821000702','헤럴드경제, 2023.08'),('투루 서비스 황금연휴 사전 예약 및 이용량 증가','https://www.segyebiz.com/newsView/20231013514797?OutUrl=naver','세계비즈, 2023.10'),('하이파킹, 김포국제공항 공식 주차대행 운영 계약','https://www.enewstoday.co.kr/news/articleView.html?idxno=1651018','이뉴스투데이, 2023.04')]),
dict(id='fount',name='파운트 로보어드바이저 자산관리 웹',when='2025.06 - 2025.12',desc='투자 성향에 맞춰 포트폴리오를 자동으로 관리하는 서비스',stack='Next.js · TypeScript · MUI · SWR · Zustand',pic='FOUNT',
 cases=[('중단한 단계부터 재개하는 비대면 계좌개설','본인 확인부터 역이체 인증까지 평균 20분이 걸렸고, 중간에 이탈하면 처음부터 다시 시작해야 했습니다.',['9단계 절차를 상태 머신으로 관리하고 단계마다 진행 상태를 서버에 저장해, 중단한 단계부터 재개하도록 구현','신분증 OCR로 이름, 주민등록번호, 주소를 자동 입력해 입력 시간을 3분 단축','비밀번호는 네이티브 앱의 보안 키패드에서 암호화해 전달하고, 웹뷰는 원문에 접근하지 못하도록 분리'],'평균 소요 시간을 20분에서 15분으로 25% 단축했고, 금융감독원 보안 기준을 충족했습니다.',''),
 ('포트폴리오 화면 렌더링 최적화','금융 데이터가 실시간으로 갱신될 때 여러 컴포넌트가 함께 렌더링되어 화면 전환이 0.5~1초 지연됐습니다.',['변경이 적은 배너와 차트 컴포넌트에 React.memo를 적용해 불필요한 리렌더링 방지','큰 화면을 차트·카드·상태 영역으로 나눠 바뀐 부분만 갱신','전역 상태는 전체가 아니라 화면에 필요한 필드만 구독'],'화면 전환 시간을 0.3초로 단축하고, 렌더링 횟수를 40% 줄였습니다.',''),
 ('장애를 먼저 감지하는 모니터링','운영 중 장애가 발생해도 개발팀이 바로 알 수 없었고, 성능 개선의 근거로 삼을 데이터도 없었습니다.',['Elastic APM으로 페이지 로딩 시간, API 응답 시간, 오류를 수집하고 오류가 발생하면 즉시 알림','Firebase Analytics와 커스텀 이벤트로 계좌개설 단계별 이탈 지점 파악'],'평균 장애 감지 시간을 15분에서 2분으로 단축했고, 병목이던 특정 API의 응답 시간도 40% 줄였습니다.','')],links=[]),
dict(id='hana1q',name='하나은행 1Q 퇴직연금 로보어드바이저',when='2024.11 - 2025.12',desc='하나은행 앱에서 IRP를 일임 운용하는 웹뷰 서비스',stack='Next.js 14 · TypeScript · TanStack Query · Zustand',pic='HANA',
 cases=[('은행 앱 안에서도 자연스러운 뒤로가기','하나은행 앱 안에서 열리는 웹 서비스라, 안드로이드 뒤로가기 버튼을 누르면 이전 화면으로 갈지, 서비스를 닫고 은행 앱으로 돌아갈지 직접 판단해야 했습니다. 서명을 마친 계약처럼 되돌아가면 안 되는 화면도 있었습니다.',['하나은행 앱의 뒤로가기 기능과 연결하는 공통 훅을 만들어 모든 화면에 적용','이전 화면과 현재 화면을 함께 기록해, 서비스를 닫아야 하는 상황 13가지를 구분','버튼을 누르는 시점의 최신 이동 기록을 읽어, 화면이 바뀌어도 올바르게 동작하도록 처리','화면 상단의 뒤로가기 버튼에도 같은 기준을 적용'],'서비스를 닫아야 하는 상황 13가지를 구분해, 완료한 단계로 되돌아가지 않고 은행 앱으로 돌아가게 했습니다.',''),
 ('이탈해도 이어지는 비대면 계약','회원가입부터 수수료 출금 등록까지 5단계를 거쳐야 해, 서명까지 마치고도 이탈하는 고객이 생길 수 있었습니다.',['서명한 계약을 서버에 저장하고, 다시 방문하면 진행 중인 계약을 찾아 이어하기를 안내하는 구조를 팀에서 구성','계약 상태에 따라 계좌 등록, 주문대리인 등록처럼 남은 단계로 바로 이동','이어하기 화면의 계약 정보 오류와, 이미 해지된 계약의 이동 흐름을 수정'],'중단 후 재방문한 사용자의 80%가 이어하기를 선택했고, 그중 90%가 계약을 완료했습니다.',''),
 ('하나은행 로그인으로 바로 시작하는 SSO 연동','하나은행 앱에 로그인한 고객은 다시 로그인하지 않고 이용할 수 있어야 했습니다. 인증에 문제가 생기면 가입부터 계좌 조회까지 모두 막히는 첫 관문이었습니다.',['인증 연동 코드를 재작성하고, 인증 결과 검증과 복호화를 서버에서 처리','회원 여부와 진입 메뉴에 따라 가입, 계좌 조회, 투자 관리, 전략 상세 화면으로 연결','인증에 실패하면 은행이 전달한 사유를 보여주는 전용 화면 추가'],'은행 앱 로그인 한 번으로 가입과 조회까지 이어지게 했고, 서비스는 금융감독원 보안 심사를 1차에 통과했습니다.',''),
 ('구형 아이폰에서도 열리는 금융 서비스','은행 고객은 오래된 휴대폰도 사용합니다. 최신 문법으로 작성한 코드를 그대로 배포하면 구형 아이폰에서 화면이 열리지 않을 수 있었습니다.',['Babel과 폴리필을 적용해 지원 범위를 iOS 12까지 확대','빌드 변환에서 빠져 있던 데이터 조회, 차트, PDF 라이브러리도 함께 변환','약관과 계약서 PDF는 구형 브라우저용 버전으로 교체해 앱 안에서 바로 표시'],'2018년에 출시된 iOS 12에서도 이용할 수 있도록 지원 범위를 넓혔습니다.','')],links=[])]

P+=[
dict(id='console',name='소프트캠프 Security365 관리센터',when='2025.12 - 현재',desc='소프트캠프 전 제품의 구독, 계정, 권한, 정책을 한곳에서 관리하는 통합 관리 사이트',stack='Vue 3 · Vite · Pinia · Vuetify 3 · Playwright',pic='CONSOLE',
 cases=[('모든 제품의 구독과 라이선스를 한곳에서','관리자는 회사가 쓰는 보안 제품을 관리센터 한곳에서 등록하고 관리합니다. 그런데 라이선스 화면은 제품마다 다른 서버를 직접 호출해, 제품이 늘수록 주소와 예외 처리도 함께 늘었습니다.',['제품 등록부터 체험 구독, 메뉴 표시까지 관리센터 안에서 이어지게 연결','구독 중이고 접속 주소가 설정된 제품만 메뉴에 표시','제품마다 따로 호출하던 라이선스 조회와 발급을 관리센터 백엔드를 거치도록 통일','실제 발급으로 이어지는 요청은 Playwright로 모킹해 안전하게 테스트'],'관리자가 제품별 사이트를 오가지 않고 구독과 라이선스를 관리합니다. 발급 시나리오 97건은 자동으로 검증합니다.',''),
 ('관리센터에서 정한 역할이 제품 권한으로','제품마다 관리자 권한을 따로 정하면 설정이 서로 어긋나기 쉽습니다. 관리센터에서 역할을 한 번 정하면, 제품의 메뉴 권한까지 맞춰져야 했습니다.',['관리자 역할 4가지에 따라 연결된 제품의 메뉴 권한이 정해지도록 연동','조회만 가능한 관리자에게는 수정과 저장 버튼이 보이지 않게 처리','새 제품을 연결할 때 비어 있는 기본 역할의 권한을 자동으로 채움','제품별 접속 정책을 조건으로 찾고 엑셀로 내려받는 기능을 추가'],'역할 하나로 관리센터와 연결된 제품의 메뉴 권한을 함께 관리합니다.',RT),
 ('여러 곳에 흩어진 직원 계정을 자동으로 동기화','고객사마다 직원 정보를 두는 곳이 달랐습니다. 여러 곳에서 동시에 가져오면 계정 정보가 서로 덮어쓰일 수도 있습니다.',['CSV 파일로 직원과 부서를 가져오는 3단계 설정 화면을 개발','파일의 항목을 계정 정보와 연결하고, 잘못된 입력은 그 자리에서 안내','정해진 주기로 자동 실행하고, 누가 언제 실행했는지 이력으로 확인','Microsoft 365, LDAP, CSV 등 4가지 방식 중 하나만 자동으로 실행되게 제한'],'직원과 부서를 직접 입력하지 않고, 고객사가 쓰던 자료에서 자동으로 가져옵니다.',''),
 ('서버 상태부터 장애 알림까지 보는 시스템 모니터링','제품을 자체 서버에 설치해 쓰는 고객사를 위해 새 모니터링 화면이 필요했습니다. 다만 데이터를 모으는 수집 서버가 아직 없는 고객사도 있어, 기존 화면을 한 번에 바꿀 수는 없었습니다.',['서버와 서비스의 상태, 저장 공간을 한 화면에서 확인하도록 개발','화면에 필요하지만 수집되지 않던 값을 찾아, 수집 서버 담당자에게 추가를 요청','수집 서버에 연결되지 않아도 화면이 깨지지 않고 연결 끊김으로 표시','기존 화면과 새 화면을 설정으로 나눠, 수집 서버가 없는 고객사는 쓰던 화면을 그대로 사용','장애 알림 메일을 설정하고 발송 이력을 확인하는 화면을 추가'],'2026년 6월 첫 개발 후 11월까지 저장 공간 표시와 장애 알림 메일 설정을 차례로 추가했습니다.',MF),
 ('쓰던 화면 그대로 옮긴 Vue 3 마이그레이션','지원이 종료된 Vue 2를 벗어나면서도 관리자가 쓰던 화면과 동작은 유지해야 했습니다. 전환 후에는 오류도 로그도 없이 가끔 흰 화면에서 멈추는 문제가 생겼습니다.',['컴포넌트 217개를 단독으로 Vue 3, Vuetify 3, Vite, Pinia 기반으로 전환하고, 기존 화면과 나란히 비교하며 동작을 맞춤','첫 화면에서 받는 JavaScript를 41% 줄이고, 318KB 크기의 아이콘 폰트를 제거','동료가 짚어 준 의심 지점 4곳의 원인이 모두 응답이 없을 때의 처리 누락임을 확인','앱 시작, 화면 전환, API 요청에 타임아웃을 적용해 흰 화면에서 멈추지 않게 수정'],'컴포넌트 217개를 전환하고, 흰 화면 문제는 2026년 9월 버전에서 해결했습니다.','')],links=[]),
dict(id='noti',name='소프트캠프 Noti 알림 서비스',when='2026.10 - 현재',desc='보안 제품의 알림을 실시간 푸시, 메일, Teams로 전달하는 서비스',stack='Go · WebSocket · RabbitMQ · Kubernetes · Microsoft Graph',pic='NOTI',
 cases=[('동시 2만 접속을 견디는 실시간 알림','사용자가 하루 종일 접속해 있는 서비스라, 접속이 몰리거나 일부 서버가 멈춰도 알림이 끊기지 않아야 했습니다.',['Go WebSocket 서버와 RabbitMQ로, 어느 서버에 접속해도 알림을 받는 구조를 팀에서 구성','팀에서 2만 세션 부하 테스트와 장애 테스트를 반복하며 메모리와 전송량 한도를 조정','운영 전환을 맡아 오토스케일링 조건, 경보 24개, 배포 자료를 점검하고 개발 환경과 다른 점을 정리'],'목표였던 동시 2만 접속을 부하 테스트로 확인하고, 운영에 필요한 구성 자료를 전달했습니다.',''),
 ('우회 기법 12가지로 검증한 알림 전송','외부 메신저로 알림을 보내다 보면 요청이 사내망으로 향하거나(SSRF), 응답이 늦을 때 같은 알림이 여러 번 전송될 수 있습니다. 설계 초안에는 이런 경우의 처리 기준이 없었습니다.',['운영과 같은 CPU 한도(0.7코어)에서 응답 없는 요청 3,000건이 쌓여 있어도 다른 요청의 95%가 1.6ms 안에 처리되는 것을 확인','주소 차단 방식 3가지를 우회 기법 12가지로 테스트해, 모두 막아낸 방식을 제안','이미 전달된 요청을 재전송하지 않으면, 같은 알림의 전송 횟수가 3번에서 1번으로 줄어드는 것을 확인'],'테스트 결과를 근거로 전송 방식을 제안했고, 사내망 호출 차단을 1차 개발에 반영했습니다.',''),
 ('배포 없이 추가하는 알림 채널','알림을 보낼 곳이 늘 때마다 새로 개발하고 배포하는 방식으로는, 고객사가 원하는 메신저를 빠르게 지원하기 어려웠습니다.',['선임이 작성한 설계를 검토하고, 실제 웹훅으로 테스트해 정해지지 않은 항목을 구체화','HTTP 기반 공통 채널을 만들어, 주소와 형식을 담은 연동 정의만 등록하면 새 대상으로 전송','회사 관리자가 직접 연동을 설정하고, 변경 이력이 남도록 전송·설정 API 13종을 개발'],'새 연동 대상을 추가 개발이나 배포 없이 등록할 수 있게 했고, 1차 개발을 마쳐 개발 환경에 반영했습니다.',''),
 ('제품이 달라도 형식이 같은 Teams 알림','문서 권한 요청, 결재, 파일 공유처럼 성격이 다른 알림을 Teams에 표시해야 했습니다. Teams 알림에는 서식을 넣을 수 없고, 화면으로 넘길 수 있는 값도 1,000바이트로 제한됩니다.',['제품은 서비스 이름, 제목, 메시지만 보내고, 표시 방식은 공통 정의 하나로 관리','알림을 누르면 열리는 화면도 하나로 통일하고, 필요한 값만 주소로 전달','회사마다 다른 값은 Teams 앱 ID 하나로 줄여 설정에 보관'],'테스트 환경에서 서로 다른 알림 3종이 같은 형식으로 Teams에 도착하는 것을 확인했습니다.','')],links=[])]
import screens
# 사례마다 제목 아래에 크게 보여줄 대표 수치: (이전, 이후, 설명). cases와 같은 순서
STAT={
'hiparking':[('87%','99.2%','메시지 발송 성공률'),('90.5%','98.7%','차량관제 동기화율'),('850ms','95ms','차량번호 검색 시간')],
'fount':[('20분','15분','비대면 계좌개설 평균 소요 시간'),('0.5~1초','0.3초','포트폴리오 화면 전환 시간'),('15분','2분','평균 장애 감지 시간')],
'hana1q':[('','13가지','서비스를 닫고 은행 앱으로 돌아가는 상황'),('','90%','이어하기를 선택한 사용자의 계약 완료율'),('','4곳','다시 로그인하지 않고 바로 연결되는 화면'),('','iOS 12','지원하는 최소 iOS 버전')],
'console':[('','9종','관리센터에서 관리하는 보안 제품'),('','4가지','제품 메뉴 권한까지 정하는 관리자 역할'),('','4가지','직원 계정을 가져오는 방식'),('','한 화면','서버와 서비스 상태, 저장 공간 확인'),('','217개','단독으로 Vue 3로 전환한 컴포넌트')],
'noti':[('','2만 세션','팀이 부하 테스트로 확인한 동시 접속'),('3번','1번','응답이 늦을 때 같은 알림이 전송된 횟수(테스트 결과)'),('','13종','직접 개발한 전송·설정 API'),('','3종','공통 정의 하나로 형식을 통일한 알림')]}
for p in P: assert len(STAT[p['id']])==len(p['cases']),p['id']
def stat(p,i):
    a,b,c=STAT[p['id']][i]
    return f'<p class="stat">{f"<span>{a} →</span> " if a else ""}<b>{b}</b><br>{c}</p>'
# 핵심 기술: (이름, 왜 썼는지)
TECH={
'console':[('Vue 3 마이그레이션','지원이 종료된 Vue 2에서 전환해, 유지보수하기 쉬운 기반을 마련했습니다.'),('초기 로딩 최적화','첫 화면에서 받는 JavaScript를 41% 줄이고 아이콘 폰트를 제거했습니다.'),('Playwright','실제 제품 서버를 호출하지 않고 발급 시나리오를 검증했습니다.')],
'noti':[('Go','여러 채널로 알림을 보내는 백엔드를 개발했습니다.'),('WebSocket과 RabbitMQ','서버가 여러 대여도 접속 중인 사용자에게 알림을 바로 전달하게 했습니다.'),('HTTP 공통 채널','연동 정의만 등록하면 새 메신저로도 알림을 보낼 수 있게 했습니다.')],
'hiparking':[('Redis','여러 인스턴스가 메시지를 중복 발송하지 않도록 분산 락을 걸었습니다.'),('TCP 소켓 통신','공항 차량관제 시스템과 입출차 정보를 주고받는 데 사용했습니다.'),('MySQL 검색 최적화','차량번호 뒷자리만으로 빠르게 찾도록 저장 방식부터 바꿨습니다.')],
'fount':[('상태 머신','계좌개설 9단계의 진행 상태를 관리해, 중단한 단계부터 재개하게 했습니다.'),('React 렌더링 최적화','금융 데이터가 실시간으로 바뀌어도 화면이 느려지지 않게 했습니다.'),('Elastic APM','장애를 고객보다 먼저 감지하고 느린 API를 찾아냈습니다.')],
'hana1q':[('웹뷰 연동','은행 앱의 뒤로가기, 로그인, 창 닫기 기능을 웹 화면과 연결했습니다.'),('Next.js 서버 컴포넌트','계약과 자산 정보를 서버에서 모아 화면에 전달했습니다.'),('Babel과 폴리필','iOS 12를 쓰는 고객도 같은 서비스를 이용할 수 있게 했습니다.')]}
# 서비스가 하는 일: 이름만으로 알기 어려운 프로젝트에만 핵심 기술 앞에 보여 줌
ABOUT={'console':('관리센터에서 하는 일',[('제품과 구독','회사가 쓸 보안 제품을 등록하고, 구독 현황과 라이선스를 관리합니다.'),('계정과 권한','직원과 부서를 등록하거나 외부 시스템에서 동기화하고, 관리자 권한을 나눕니다.'),('정책과 운영','보안 정책을 정하고, 관리 기록과 서버 상태를 확인합니다.')])}
def about(p): return f'<section class="tech"><h2>{ABOUT[p["id"]][0]}</h2><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in ABOUT[p['id']][1])+'</dl></section>' if p['id'] in ABOUT else ''
def tech(p): return '<section class="tech"><h2>핵심 기술</h2><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in TECH[p['id']])+'</dl></section>'
# 파운트, 하나은행의 실제 캡처가 준비되면 screens.shot(...)을 이미지로 바꾸면 됩니다.
HI='<div class="shot"><div class="pc"><img src="hiparking-pc.jpg" width="1920" height="1200" alt="김포공항 공식 주차대행 사이트의 PC 첫 화면"></div><div class="ph"><img src="hiparking-mobile.jpg" width="780" height="3700" alt="휴대폰 예약 화면"></div></div>'
def row(cls,label,n,on,total,unit): return f'<div class="row {cls}"><p><b>{label}</b><span><b class="n">{total}</b>{unit}</span></p><div class="dots">'+''.join(f'<i{" class=on" if i<on else ""}></i>' for i in range(n))+'</div></div>'
AGAIN='<button type="button" class="again">다시 보기</button>'
FOUNT='<div class="demo" data-demo="fount"><h3>6단계까지 마치고 나갔다 돌아오면</h3>'+row('old','이전: 처음부터 다시',15,15,15,'단계 진행')+row('new','지금: 이어서',15,9,9,'단계 진행')+f'<p class="cap">계좌개설 9단계 예시. 벌어진 틈이 이탈한 시점</p>{AGAIN}</div>'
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
# 첫 화면에 보여줄 대표 성과: (이전, 이후, 설명). LB는 색인에 쓰는 짧은 설명, CO는 짧은 이름
FIN={'noti':('','2만 세션','동시 접속 부하 테스트'),'console':('','9종','한곳에서 관리하는 보안 제품'),'fount':('20분','15분','비대면 계좌개설 평균 소요 시간'),'hana1q':('','90%','이어하기 후 계약 완료율'),'hiparking':('87%','99.2%','메시지 발송 성공률')}
LB={'noti':'부하 테스트','console':'관리하는 제품','fount':'계좌개설','hana1q':'이어하기 후 완료율','hiparking':'발송 성공률'}
CO={'noti':'소프트캠프 Noti','console':'소프트캠프 관리센터','fount':'파운트','hana1q':'하나은행 1Q','hiparking':'하이파킹'}
def val(a,b,t='strong'): return f'{a+" → " if a else ""}<{t}>{b}</{t}>'
def idx(p): a,b,c=FIN[p['id']]; return f'<li><a href="#{p["id"]}"><b>{CO[p["id"]]}</b><span>{p["cases"][0][0] if p["id"]!="hana1q" else p["cases"][1][0]}</span><em>{LB[p["id"]]} {val(a,b)}</em></a></li>'
def work(p): a,b,c=FIN[p['id']]; return f'<article class="{p["id"]}"><div class="pic" data-p="{p["id"]}">{p["pic"]}</div><div class="txt"><h3><a href="#{p["id"]}">{p["name"]}</a></h3><p>{p["desc"]}</p><p class="s">{p["stack"]}</p><p class="fin">{c} {val(a,b)}</p></div></article>'
def toc(p): return '<ol class="toc">'+''.join(f'<li><button type="button" data-go="{p["id"]}-{k}"><span>{c[0]}</span><b>{STAT[p["id"]][k][1]}</b></button></li>' for k,c in enumerate(p['cases']))+'</ol>'
def body(q,s,r): return f'<div><h3>문제</h3><p>{q}</p><h3>해결</h3><ul class="do">{"".join(f"<li>{x}</li>" for x in s)}</ul><h3>결과</h3><p class="r">{r}</p></div>'
def case(i,p):
    n=P[(i+1)%len(P)]
    c=''.join(f'<section class="case" id="{p["id"]}-{k}"><div class="side"><div><h2>{t}</h2>{stat(p,k)}</div></div>{body(q,s,r)}{f}</section>' for k,(t,q,s,r,f) in enumerate(p['cases']))
    l='<section class="case"><h2>서비스 링크와 관련 기사</h2><ul class="do">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a>{" ("+w+")" if w else ""}</li>' for t,u,w in p['links'])+'</ul></section>' if p['links'] else ''
    return f'<main id="{p["id"]}" class="view {p["id"]}" hidden><div class="top"><div class="wrap"><a class="more" href="#work">← 프로젝트 목록</a><div><h1>{p["name"]}</h1><p>{p["desc"]}</p><p class="s">{p["when"]}<br>{p["stack"]}</p></div>{toc(p)}</div></div><div class="wrap"><div class="pic">{p["pic"]}</div>{p["note"]}{about(p)}{tech(p)}{c}{l}<a class="next" href="#{n["id"]}"><span>다음 프로젝트</span>{n["name"]} →</a></div></main>'
# AX: 프로젝트와 별개로, AI와 자동화로 일하는 방식을 바꾼 일. AXI는 첫 화면과 차례에 쓰는 (제목, 수치, 설명)
AXT='개발 과정에 넣은 AI'
AXP='전사 AI TFT 1기로 활동했습니다. 테스트 실패를 고치는 봇을 만들어 실제 빌드에 썼고, 개인 프로젝트로 회사가 쓴 AI 비용의 효과를 보여 주는 서비스 airoi를 개발하고 있습니다.'
BOT=[('감지','10분마다 Jenkins를 확인해 새로 실패한 빌드만 고름'),('분석','같은 폴더의 다른 테스트와 비교하고, 원인을 두 번 따로 분석해 교차 확인'),('판단','테스트 코드 문제인지, 사람이 봐야 할 문제인지 구분'),('수정','고쳐서 커밋하고 빌드를 다시 실행'),('보고','통과한 빌드와 커밋을 Teams로 알림')]
LOG=[('화면 테스트 2건','화면이 다 뜨기 전에 누르고, 닫히지 않은 다른 창까지 함께 기다림','첫 수정으로 통과'),('백업 복원 테스트 1건','복원할 항목이 화면에 나오기 전에 버튼을 찾음','두 번째 수정에서 통과'),('로그인 실패로 149건 건너뜀','실행 환경에 계정 설정이 빠짐','고치지 않고 담당자에게 알림')]
MSG='<div class="msgs"><div class="msg bad"><p class="s">8월 28일 15:46</p><h3>실패 감지, 자동 수정 진행 중</h3><p>134개 통과, 2개 실패</p><p><b>원인</b> 설정 화면이 뜨기 전에 스위치를 누름. 앱 오류가 아니라 테스트의 대기 시점 문제</p><p><b>수정</b> 같은 폴더의 다른 테스트처럼, 화면이 보인 뒤에 누르도록 변경</p></div><div class="msg good"><p class="s">8월 28일 17:15</p><h3>수정 완료</h3><p>다시 실행한 빌드 성공</p><p>고친 테스트 2개, 첫 번째 시도</p></div></div><p class="note">실제 Teams 알림의 내용을 줄여 다시 그린 예시입니다.</p>'
def sec(k,t,n,d,q,l,e,extra=''): return f'<section class="case" id="ax-{k}"><div class="side"><div><h2>{t}</h2><p class="stat"><b>{n}</b><br>{d}</p></div></div>{body(q,l,e)}{extra}</section>'
FLOW='<figure class="wide"><h3>봇이 일하는 순서</h3><ol class="flow">'+''.join(f'<li><b>{x}</b>{y}</li>' for x,y in BOT)+'</ol></figure>'
TAB='<figure class="wide"><h3>실제로 처리한 실패</h3><div class="log"><table><thead><tr><th>실패</th><th>봇이 찾은 원인</th><th>처리 결과</th></tr></thead><tbody>'+''.join(f'<tr><th>{x}</th><td>{y}</td><td><b>{z}</b></td></tr>' for x,y,z in LOG)+'</tbody></table></div></figure>'
C1=sec(0,'실패한 테스트를 스스로 고치는 봇','89분','테스트 2건의 실패를 알린 뒤, 사람 손 없이 고쳐 빌드가 통과하기까지','자동 테스트 150여 건 중 하나라도 실패하면, 결과 화면을 열어 원인을 찾고 테스트를 고친 뒤 빌드를 다시 돌려야 했습니다.',['처음에는 원인과 수정안을 알리고, 담당자가 수락해야만 고치도록 설계','실제 실패로 확인한 뒤, 테스트 코드 문제는 수락 없이 바로 고치도록 범위를 넓힘','비밀번호나 빌드 설정이 필요한 문제는 고치지 않고 사람에게 넘김'],'테스트 3건을 고쳐 모두 통과시켰습니다. 149건이 한꺼번에 실행되지 않은 날에는 실행 환경의 설정 누락을 찾아내고, 코드는 건드리지 않았습니다.',FLOW+TAB)
C2=sec(1,'계획부터 검증하는 AI 개발','20건','코드를 쓰기 전에 개발 계획서에서 찾은 수정 사항','AI는 계획이 틀려도 그대로 구현합니다. 실제 코드와 어긋난 계획은 구현이 끝난 뒤에야 드러나기 쉽습니다.',['팀이 만든 하네스 MCP로, AI가 부서의 개발 절차와 금지 사항을 먼저 읽고 작업','Noti 새 알림 채널의 계획서를 구현 전에 실제 코드, 개발 서버 동작과 대조','구현 후에는 작성 과정을 모르는 새 AI 세션에 코드 리뷰를 맡김'],'실제 동작과 다른 부분 8건, 문서 안에서 서로 어긋난 부분 12건을 구현 전에 찾았습니다. 이후 이 채널을 확장할 때는 자동 테스트 990개를 모두 통과했습니다.')
RF=[('연결','GitHub에서 한 달 동안 병합된 PR을 가져옴'),('입력','AI 도구별 구독료와 계정 수를 등록'),('계산','PR 1건당 비용과 AI를 쓴 PR의 비율을 지난달과 비교'),('점검','되돌린 PR과 긴급 수정이 늘었는지 확인'),('보고','한 화면으로 정리하고 PDF나 이미지로 저장')]
RQ=[('AI에 얼마를 썼나','월 구독료, 쓰지 않는 계정의 비용, 어느 팀이 썼는지 알 수 없는 금액'),('그만큼 만들어 냈나','병합된 PR 수, PR 1건당 비용, AI를 쓴 PR의 비율'),('품질은 괜찮은가','되돌린 PR과 긴급 수정의 비율. 나빠지면 비용이 줄었어도 성과 판정을 보류'),('이 숫자를 믿어도 되나','데이터 확신도(낮음, 중간, 높음)와 그 이유'),('다음 달에는 무엇을 할까','시도할 일과 담당 팀, 기한')]
ROI='<figure class="wide"><h3>airoi가 일하는 순서</h3><ol class="flow">'+''.join(f'<li><b>{x}</b>{y}</li>' for x,y in RF)+'</ol></figure><figure class="wide"><h3>한 화면에서 답하는 질문</h3><div class="log"><table><thead><tr><th>질문</th><th>화면에 보여 주는 것</th></tr></thead><tbody>'+''.join(f'<tr><th>{x}</th><td>{y}</td></tr>' for x,y in RQ)+'</tbody></table></div></figure>'
CR=sec(2,'airoi: 회사가 쓴 AI 비용의 효과를 보여 주는 서비스','개발 중','개인 프로젝트<br>Java, Next.js','회사는 매달 AI 구독료를 내지만, 그만큼 효과가 있었는지 답하기 어렵습니다. 비용은 결제 내역에, 결과는 코드 저장소에 따로 있기 때문입니다.',['회사 대표나 개발 책임자가 한 달에 한 번, 한 화면으로 확인하는 서비스로 설계','비용만 보지 않고, 되돌린 코드가 늘었는지도 함께 확인','개인 감시 도구가 되지 않도록 팀 단위로만 보여 주고 개인 순위는 매기지 않음'],'로그인부터 GitHub 집계, 월간 화면까지 동작합니다. 실제 저장소의 한 달 병합 PR 53건을 GitHub 기록과 똑같이 집계했습니다. 다음 단계는 직접 입력하는 AI 사용량과 비용을 자동으로 가져오는 것입니다.',ROI)
C3='<section class="case" id="ax-3"><div class="side"><h2>동료들과 나눈 도구</h2></div><div class="tools"><div><h3>릴리스 노트 초안 스킬</h3><p>커밋을 읽고 기존 문서 형식으로 초안을 작성합니다. 동료가 이를 바탕으로 Azure DevOps 연동 버전을 만들었습니다.</p></div><div><h3>빌드 대기 알림</h3><p>배포일에 밀린 빌드의 순번, 예상 시간, 성공 여부를 팝업으로 알려 줍니다.</p></div></div></section>'
AXI=[('실패한 테스트를 스스로 고치는 봇','89분','테스트 2건의 실패를 알린 뒤, 사람 손 없이 고쳐 빌드가 통과하기까지'),('계획부터 검증하는 AI 개발','20건','코드를 쓰기 전에 개발 계획서에서 찾은 수정 사항'),('airoi: 회사가 쓴 AI 비용의 효과를 보여 주는 서비스','개발 중','개인 프로젝트. AI에 쓴 비용, 만든 결과, 품질을 한 화면에서 확인')]
STEPS='<ol class="steps" aria-label="봇이 일하는 순서">'+''.join(f'<li>{x}</li>' for x,_ in BOT)+'</ol>'
AXB=f'<section class="axb wrap" id="axb"><div><h2>{AXT}</h2><p>{AXP}</p><a class="more" href="#ax">AX 사례 자세히 보기</a></div><ul>'+''.join(f'<li><h3>{t}</h3><p>{d}</p><b>{n}</b>{"" if k else STEPS}</li>' for k,(t,n,d) in enumerate(AXI))+'</ul></section>'
AXV=f'<main id="ax" class="view ax" hidden><div class="top"><div class="wrap"><a class="more" href="#home">← 첫 화면</a><div><h1>{AXT}</h1><p>{AXP}</p></div><ol class="toc">'+''.join(f'<li><button type="button" data-go="ax-{k}"><span>{t}</span><b>{n}</b></button></li>' for k,(t,n) in enumerate([(t,n) for t,n,_ in AXI]+[('동료들과 나눈 도구','2개')]))+f'</ol></div></div><div class="wrap">{MSG}{C1}{C2}{CR}{C3}<a class="next" href="#work"><span>이어서</span>프로젝트 보기 →</a></div></main>'
CSS=open('style.css',encoding='utf-8').read()
html=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>권영균 포트폴리오</title>
<meta name="claude:search" content="개발자 권영균의 개인 포트폴리오 웹사이트. 제목과 소개로 시작해 보안 서비스 관리센터, 알림 서비스, 로보어드바이저, 퇴직연금, 공항 발렛 프로젝트를 실제 화면과 움직이는 그림, 이전·이후 수치로 보여주고, AI와 자동화로 일하는 방식을 바꾼 AX 사례를 따로 모았으며, 각 프로젝트의 문제, 해결, 결과를 상세 화면에서 읽을 수 있습니다.">
<meta name="description" content="공감을 코드로 구현하는 개발자 권영균의 포트폴리오">
<style>
{CSS}</style></head><body>
<header class="nav"><div class="wrap"><a class="me" href="#home">권영균</a><nav><a href="#ax">AX</a><a href="#work">프로젝트</a><a href="#career">이력</a><a href="#contact">연락처</a></nav></div></header>
<main id="home" class="view"><div class="hero"><div class="wrap"><div class="say"><h1>공감을 코드로 구현하는<br>개발자 권영균입니다</h1><p>소비자학을 전공해서, 기능을 만들기 전에 사용자가 어디서 불편을 느끼는지부터 살핍니다. 공항 발렛과 로보어드바이저 서비스를 거쳐, 지금은 보안 기업 소프트캠프에서 전 제품을 통합 관리하는 관리센터와 알림 서비스를 개발합니다.</p><div class="go2"><a class="btn" href="mailto:dudrbs10400@gmail.com">이메일 보내기</a><a href="https://github.com/MrFabulous00" target="_blank" rel="noopener">GitHub</a></div></div><div class="face"><img src="profile.jpg" width="496" height="636" alt="권영균 프로필 사진"></div></div></div>
<ul class="idx wrap" aria-label="프로젝트와 대표 성과">{''.join(map(idx,P))}</ul>
{AXB}
<section class="works wrap"><h2>프로젝트</h2><div id="work">{''.join(map(work,P))}</div><p class="note">하이파킹은 실제 서비스 화면입니다. 나머지는 업무 내용을 바탕으로 만든 예시 화면이며 이름, 금액, 내용은 가상입니다.</p></section>
<div class="info wrap" id="career"><h2>이력</h2><ul><li><span>2025.12 - 현재</span><div><b>소프트캠프</b><br>전 제품을 통합 관리하는 Security365 관리센터와 Noti 알림 서비스 개발</div></li><li><span>2024.11 - 2025.12</span><div><b>파운트(Fount)</b><br>로보어드바이저 자산관리 서비스와 하나은행 1Q 퇴직연금 웹뷰 개발</div></li><li><span>2021.11 - 2024.11</span><div><b>휴맥스모빌리티</b><br>인천·김포공항 공식 발렛 서비스를 풀스택으로 개발하고 운영. 일일 이용객 300명 → 2,000명 이상</div></li></ul>
<h2>기술</h2><ul><li><span>Frontend</span><div>Next.js(React), Vue 3, Nuxt.js, TypeScript</div></li><li><span>Backend</span><div>Node.js, Koa, Sequelize, MySQL, Go</div></li></ul>
<h2>학력, 자격, 활동</h2><ul><li><span>2021.02</span><div>인하대학교 소비자학과 졸업</div></li><li><span>2024.12</span><div>정보처리기사</div></li><li><span>2024.12 -</span><div>새싹(SeSAC) SW 개발자 모의 멘토링</div></li><li><span>어학</span><div>TOEIC Speaking and Writing IM</div></li></ul></div></main>
{''.join(case(i,p) for i,p in enumerate(P))}{AXV}
<footer id="contact"><div class="wrap"><a class="mail" href="mailto:dudrbs10400@gmail.com">dudrbs10400@gmail.com</a><a href="https://github.com/MrFabulous00" target="_blank" rel="noopener">github.com/MrFabulous00</a></div></footer>
<script>\n{open('main.js',encoding='utf-8').read()}</script></body></html>'''
open('index.html','w',encoding='utf-8').write(html)
