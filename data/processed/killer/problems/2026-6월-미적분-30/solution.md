30. 출제의도 : 합성함수의 미분법과 절댓값이 포함된 함수의 미분가능성을 이용하여 삼차함수의 조건을 찾고 함숫값의 최솟값을 구할 수 있는가?

정답풀이 :
$s(x)=\dfrac{2}{1+e^{-x}}$라 하면
$s'(x)=\dfrac{2e^{-x}}{(1+e^{-x})^2}>0$
이므로 $s(x)$는 증가하고, 치역은 열린구간 $(0,2)$이다.
또한 $2-s(x)=\dfrac{2e^{-x}}{1+e^{-x}}$이므로
$s'(x)=\dfrac{1}{2}s(x)\{2-s(x)\}$
이다.
$s(0)=1$, $s(\ln3)=\dfrac{2}{1+\frac{1}{3}}=\dfrac{3}{2}$, $s(-\ln3)=\dfrac{2}{1+3}=\dfrac{1}{2}$
이고, $s'(-\ln3)=\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{3}{2}=\dfrac{3}{8}$이다.
$g(x)=|f(s(x))|$이므로 $u=s(x)$로 놓으면 $g(x)$의 성질은 열린구간 $(0,2)$에서 함수 $y=|f(u)|$의 성질로 바꾸어 생각할 수 있다.
$f(u)\neq0$인 $u=s(x)$에서 합성함수의 미분법에 의하여
$g'(x)=\pm f'(s(x))s'(x)$ (복부호는 $f(s(x))$의 부호와 같음) ⋯⋯ ㉠

조건 (가)에서 $g(0)=|f(1)|>0$이고 $g(x)$가 $x=0$에서 극소이므로 $g'(0)=0$, 즉 $f'(1)=0$이다.
$f(1)$의 부호에 따라 경우를 나누어 보자.

(i) $f(1)>0$일 때,
$|f(u)|$가 $u=1$에서 극소이므로 $f(u)$는 $u=1$에서 극소이다.
최고차항의 계수가 1인 삼차함수는 극솟값을 갖는 점보다 오른쪽에서 증가하므로 $f\left(\dfrac{3}{2}\right)>f(1)>0$, $f'\left(\dfrac{3}{2}\right)>0$이다.
㉠에서 $g'(\ln3)=f'\left(\dfrac{3}{2}\right)s'(\ln3)>0$이 되어 조건 (나)에 모순이다.

(ii) $f(1)<0$일 때,
$|f(u)|=-f(u)$가 $u=1$에서 극소이므로 $f(u)$는 $u=1$에서 극대이다.
따라서 $f'(u)=3(u-1)(u-\beta)$ $(\beta>1)$로 놓을 수 있고, $f(u)$는 $u\le1$에서 증가, $1\le u\le\beta$에서 감소하며 $f(\beta)<f(1)<0$이다.
$f\left(\dfrac{3}{2}\right)\ge0$이면 $\dfrac{3}{2}>\beta$이고 $f(u)$는 $u=\dfrac{3}{2}$에서 증가하므로 $g'(\ln3)\ge0$이다.
즉, $f\left(\dfrac{3}{2}\right)<0$이고 ㉠에서 $g'(\ln3)=-f'\left(\dfrac{3}{2}\right)s'(\ln3)<0$이어야 하므로
$f'\left(\dfrac{3}{2}\right)>0$, 즉 $1<\beta<\dfrac{3}{2}$ ⋯⋯ ㉡
이다.

$g(x)$가 실수 전체의 집합에서 미분가능해야 하므로 방정식 $f(u)=0$의 근을 살펴보자.
$f(u)$는 $u<\beta$에서 $f(u)\le f(1)<0$이므로 방정식 $f(u)=0$의 실근은 $u>\beta$에서 하나뿐이고, 이 근 $r$에서 $f'(r)>0$이다.
$r<2$이면 $u=r$의 좌우에서 $f(u)$의 부호가 바뀌고 $f'(r)\neq0$이므로 $g(x)$는 $s(x)=r$인 $x$에서 미분가능하지 않다.
따라서 $r\ge2$, 즉 $f(2)\le0$ ⋯⋯ ㉢
이어야 하고, 이때 $(0,2)$에서 $f(u)<0$이므로 $g(x)$는 실수 전체의 집합에서 미분가능하다.

이제 조건 (나)의 등식을 이용하자.
$f\left(\dfrac{1}{2}\right)<0$이고 $f'\left(\dfrac{1}{2}\right)=3\times\left(-\dfrac{1}{2}\right)\times\left(\dfrac{1}{2}-\beta\right)=\dfrac{3}{2}\left(\beta-\dfrac{1}{2}\right)>0$이므로
$|g'(-\ln3)|=f'\left(\dfrac{1}{2}\right)\times\dfrac{3}{8}$, $g(-\ln3)=-f\left(\dfrac{1}{2}\right)$
에서
$f\left(\dfrac{1}{2}\right)=-\dfrac{3}{2}\left(\beta-\dfrac{1}{2}\right)$
이다.
$f(u)$를 $f'(u)$의 정적분으로 나타내면
$f(1)-f\left(\dfrac{1}{2}\right)=\int_{\frac{1}{2}}^{1}3(u-1)(u-\beta)\,du$
$=\left[u^3-\dfrac{3}{2}(1+\beta)u^2+3\beta u\right]_{\frac{1}{2}}^{1}=\dfrac{3\beta-2}{8}$
이므로
$f(1)=-\dfrac{3}{2}\beta+\dfrac{3}{4}+\dfrac{3\beta-2}{8}=\dfrac{1}{2}-\dfrac{9}{8}\beta$
이고, ㉡에서 $f(1)<0$을 만족시킨다.
또
$f(2)-f(1)=\int_{1}^{2}3(u-1)(u-\beta)\,du=\left[u^3-\dfrac{3}{2}(1+\beta)u^2+3\beta u\right]_{1}^{2}=\dfrac{5}{2}-\dfrac{3}{2}\beta$
이므로
$f(2)=3-\dfrac{21}{8}\beta$
㉢에서 $3-\dfrac{21}{8}\beta\le0$, 즉 $\beta\ge\dfrac{8}{7}$이다.
㉡과 함께 $\dfrac{8}{7}\le\beta<\dfrac{3}{2}$이다.

(i), (ii)에서
$g(0)=|f(1)|=\dfrac{9}{8}\beta-\dfrac{1}{2}$
이고 이 값은 $\beta=\dfrac{8}{7}$일 때 최소이다.
이때 $f(2)=0$이고 $(0,2)$에서 $f(u)<0$이므로 모든 조건을 만족시킨다.
따라서 $g(0)$의 최솟값은
$\dfrac{9}{8}\times\dfrac{8}{7}-\dfrac{1}{2}=\dfrac{11}{14}$
이므로 $p=14$, $q=11$이고 $p+q=25$

정답 25
