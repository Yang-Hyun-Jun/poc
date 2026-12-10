21. 출제의도 : 로그함수의 미분법과 함수의 극한을 이용하여 다항함수를 구할 수 있는가?

정답풀이 :
로그함수의 미분법에 의하여
$$F'(x)=\frac{f'(x)}{f(x)},\quad G'(x)=\frac{g'(x)}{g(x)}+\frac{\cos x}{\sin x}$$
이다.

먼저 $\displaystyle\lim_{x\to1}(x-1)F'(x)=3$에서 $x=1$이 방정식 $f(x)=0$의 몇 중근인지 확인하자.
$f(1)\neq0$이면 $\displaystyle\lim_{x\to1}(x-1)\frac{f'(x)}{f(x)}=0\times\frac{f'(1)}{f(1)}=0$이므로 조건을 만족시키지 않는다.
따라서 $f(1)=0$이고, $f(x)=(x-1)^n p(x)$ ($n$은 자연수, $p(x)$는 $p(1)\neq0$인 다항함수)로 놓을 수 있다.
$$\frac{f'(x)}{f(x)}=\frac{n(x-1)^{n-1}p(x)+(x-1)^n p'(x)}{(x-1)^n p(x)}=\frac{n}{x-1}+\frac{p'(x)}{p(x)}$$
이므로
$$\lim_{x\to1}(x-1)F'(x)=\lim_{x\to1}\left\{n+(x-1)\frac{p'(x)}{p(x)}\right\}=n$$
$n=3$이고 $f(x)$는 최고차항의 계수가 $1$인 사차함수이므로
$$f(x)=(x-1)^3(x-c)\quad(c\text{는 상수})$$

같은 방법으로 $x\to0$일 때 $G'(x)$를 살펴보자.
$g(x)=x^m q(x)$ ($m$은 $0$ 이상의 정수, $q(x)$는 $q(0)\neq0$인 다항함수)로 놓으면
$$G'(x)=\frac{m}{x}+\frac{q'(x)}{q(x)}+\frac{\cos x}{\sin x}$$
$$xG'(x)=m+x\frac{q'(x)}{q(x)}+\frac{x}{\sin x}\cos x$$
이므로 $\displaystyle\lim_{x\to0}xG'(x)=m+1$이다.
$f(0)$의 값에 따라 다음과 같이 경우를 나눌 수 있다.
(i) $f(0)\neq0$, 즉 $c\neq0$일 때,
  $\displaystyle\lim_{x\to0}xF'(x)=0\times\frac{f'(0)}{f(0)}=0$이므로
  $$\lim_{x\to0}\frac{F'(x)}{G'(x)}=\lim_{x\to0}\frac{xF'(x)}{xG'(x)}=\frac{0}{m+1}=0$$
  이 되어 조건을 만족시키지 않는다.
(ii) $f(0)=0$, 즉 $c=0$일 때,
  $f(x)=x(x-1)^3$이므로 $F'(x)=\dfrac{1}{x}+\dfrac{3}{x-1}$이고 $\displaystyle\lim_{x\to0}xF'(x)=1$이다.
  $$\lim_{x\to0}\frac{F'(x)}{G'(x)}=\lim_{x\to0}\frac{xF'(x)}{xG'(x)}=\frac{1}{m+1}=\frac{1}{4}$$
  에서 $m=3$이다.
  $g(x)$는 최고차항의 계수가 $1$인 삼차함수이므로 $g(x)=x^3$이다.
(i), (ii)에서 $f(x)=x(x-1)^3$, $g(x)=x^3$이다.
따라서
$$f(3)+g(3)=3\times2^3+3^3=24+27=51$$

정답 ④
