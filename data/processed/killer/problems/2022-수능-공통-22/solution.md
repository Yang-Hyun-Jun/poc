22. 출제의도 : 구간에서 도함수의 실근의 개수로 정의된 함수의 극한을 이용하여 삼차함수를 구할 수 있는가?

정답풀이 :
$f'(x)$는 최고차항의 계수가 $\frac{3}{2}$인 이차함수이다.
조건 (나)에서 $g(t)=2$인 $t$가 존재하므로 방정식 $f'(x)=0$은 서로 다른 두 실근을 가져야 한다.
두 실근을 $\alpha$, $\beta$ $(\alpha<\beta)$라 하면
$$f'(x)=\frac{3}{2}(x-\alpha)(x-\beta)$$
이다.
$\beta-\alpha$의 값에 따라 조건 (가)를 만족시키는지 살펴보자.

(i) $\beta-\alpha<2$일 때,
  $\beta-2\le t\le\alpha$이면 닫힌구간 $[t, t+2]$가 $\alpha$, $\beta$를 모두 포함하므로 $g(t)=2$이다.
  $\beta-2<a<\alpha$인 실수 $a$에 대하여
  $\lim_{t\to a+}g(t)+\lim_{t\to a-}g(t)=2+2=4>2$
  이므로 조건 (가)를 만족시키지 않는다.
(ii) $\beta-\alpha>2$일 때,
  길이가 $2$인 닫힌구간이 $\alpha$, $\beta$를 동시에 포함할 수 없으므로 $g(t)\le 1$이고, 조건 (나)를 만족시키지 않는다.
(iii) $\beta-\alpha=2$일 때,
  $g(t)=2$인 것은 $t=\alpha$일 때뿐이다.
  $\alpha-2\le t<\alpha$ 또는 $\alpha<t\le\alpha+2$일 때 $g(t)=1$이고, 그 외에는 $g(t)=0$이다.
  $\lim_{t\to\alpha-}g(t)=1$, $\lim_{t\to\alpha+}g(t)=1$이므로 합은 $2$이고, 다른 모든 실수 $a$에서도 합이 $2$ 이하이므로 조건 (가)를 만족시킨다.

(i), (ii), (iii)에서 $\beta=\alpha+2$이고
$$f'(x)=\frac{3}{2}(x-\alpha)(x-\alpha-2)$$
$g(t)=2$인 $t$는 $\alpha$뿐이므로 조건 (나)에서 $f(1)=f(4)=\alpha$이다.
따라서 상수 $c$에 대하여
$$f(x)=\frac{1}{2}(x-1)(x-4)(x-c)+\alpha$$
로 놓을 수 있다. 이때
$$f'(x)=\frac{3}{2}x^2-(5+c)x+\frac{5c+4}{2}$$
이고
$$\frac{3}{2}(x-\alpha)(x-\alpha-2)=\frac{3}{2}x^2-3(\alpha+1)x+\frac{3}{2}\alpha(\alpha+2)$$
이므로 계수를 비교하면
$$5+c=3\alpha+3 \quad ⋯⋯ ㉠$$
$$5c+4=3\alpha^2+6\alpha \quad ⋯⋯ ㉡$$
㉠에서 $c=3\alpha-2$이고, 이를 ㉡에 대입하면
$$15\alpha-6=3\alpha^2+6\alpha$$
$$\alpha^2-3\alpha+2=0$$
$$\alpha=1 \text{ 또는 } \alpha=2$$

한편, 조건 (나)에서 $g(f(0))=1$이므로 $\alpha-2\le f(0)\le\alpha+2$, $f(0)\neq\alpha$이어야 한다.
$\alpha=2$이면 $c=4$이고 $f(0)=\frac{1}{2}\times(-1)\times(-4)\times(-4)+2=-6$이므로 $f(0)<0=\alpha-2$가 되어 조건에 모순이다.
$\alpha=1$이면 $c=1$이고 $f(0)=\frac{1}{2}\times(-1)\times(-4)\times(-1)+1=-1$이므로 $-1\le f(0)\le 3$, $f(0)\neq 1$을 만족시킨다.
이때 $f'(x)=\frac{3}{2}(x-1)(x-3)$이고 $g(-1)$은 닫힌구간 $[-1, 1]$에 포함된 $f'(x)=0$의 실근 $1$의 개수이므로 $g(f(0))=1$이 성립한다.

따라서 $f(x)=\frac{1}{2}(x-1)^2(x-4)+1$이므로
$$f(5)=\frac{1}{2}\times 16\times 1+1=9$$

정답 9
