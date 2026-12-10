30. 출제의도 : 합성함수의 미분법을 이용하여 극값을 갖는 점의 조건으로부터 삼차함수를 구할 수 있는가?

정답풀이 :
$\dfrac{1}{g(x)}=2+\sin f(x)$이므로 $g(x)$가 극대 또는 극소인 $x$의 값과 $\sin f(x)$가 극대 또는 극소인 $x$의 값은 같다.
$\{\sin f(x)\}'=f'(x)\cos f(x)$이므로 $g(x)$가 $x=\alpha$에서 극값을 가지려면 $f'(\alpha)=0$ 또는 $\cos f(\alpha)=0$이어야 한다.
조건 (가)에서 $2+\sin f(0)=\dfrac{5}{2}$이므로 $\sin f(0)=\dfrac{1}{2}$이고, $0<f(0)<\dfrac{\pi}{2}$이므로
$$f(0)=\frac{\pi}{6}$$
이다.
이때 $\cos f(0)\ne0$이므로 $x=0$에서 극값을 가지려면 $f'(0)=0$이어야 한다.
$f(x)$가 $x=0$에서 극값을 갖지 않으면 $x=0$의 좌우에서 $f(x)$가 증가하므로 $\sin f(x)$도 증가하여 극값을 갖지 않는다.
따라서 $f(x)$는 $x=0$에서 극값을 가지고, 다른 극값을 갖는 $x$의 값을 $\beta$라 하면
$$f'(x)=18\pi x(x-\beta),\ f(x)=6\pi x^3-9\pi\beta x^2+\frac{\pi}{6}\ (\beta\ne0)$$
이다.
$\beta$의 부호에 따라 경우를 나누어 조건 (나)를 확인하자.

(i) $\beta<0$일 때,
  $f(x)$는 $x=0$에서 극소이고 $x>0$에서 증가하므로 $\alpha_2, \alpha_3, \alpha_4, \alpha_5$는 $f(x)$의 값이 차례로 $\dfrac{\pi}{2}, \dfrac{3\pi}{2}, \dfrac{5\pi}{2}, \dfrac{7\pi}{2}$가 되는 $x$의 값이다.
  $\sin f(\alpha_2)=1$, $\sin f(\alpha_5)=-1$이므로 조건 (나)의 $\sin f(\alpha_5)=\sin f(\alpha_2)+\dfrac{1}{2}$를 만족시키지 않는다.

(ii) $\beta>0$일 때,
  $f(x)$는 $x=0$에서 극대이고 $0<x<\beta$에서 감소, $x>\beta$에서 증가한다.
  $\alpha_n$ ($n\ge2$)에서 $\sin f(\alpha_n)$의 값은 $\pm1$이거나 $\alpha_n=\beta$일 때의 $\sin f(\beta)$이다.
  ⓐ $f(\beta)\ge-\dfrac{\pi}{2}$이면 $\alpha_2=\beta$이고 $\alpha_3, \alpha_4, \alpha_5$에서 $f(x)$의 값은 차례로 $\dfrac{\pi}{2}, \dfrac{3\pi}{2}, \dfrac{5\pi}{2}$이다.
  $\sin f(\alpha_5)=1$이므로 $\sin f(\beta)=\dfrac{1}{2}$이어야 하지만 $-\dfrac{\pi}{2}\le f(\beta)<\dfrac{\pi}{6}$에서 $\sin f(\beta)<\dfrac{1}{2}$이므로 모순이다.
  ⓑ $f(\beta)<-\dfrac{\pi}{2}$이면 $\alpha_2$는 $f(x)=-\dfrac{\pi}{2}$인 $x$의 값이므로 $\sin f(\alpha_2)=-1$이고, 조건 (나)에서 $\sin f(\alpha_5)=-\dfrac{1}{2}$이어야 한다.
  $\sin f(\alpha_5)\ne\pm1$이므로 $\alpha_5=\beta$이고, $\alpha_2, \alpha_3, \alpha_4$는 $f(x)$의 값이 $-\dfrac{\pi}{2}, -\dfrac{3\pi}{2}, -\dfrac{5\pi}{2}$가 되는 $x$의 값이어야 한다.
  즉, $-\dfrac{7\pi}{2}<f(\beta)<-\dfrac{5\pi}{2}$이고 $\sin f(\beta)=-\dfrac{1}{2}$이므로
  $$f(\beta)=-\frac{17\pi}{6}$$
  이다.

(i), (ii)에서 $f(\beta)=-\dfrac{17\pi}{6}$ ($\beta>0$)이므로
$$6\pi\beta^3-9\pi\beta^3+\frac{\pi}{6}=-\frac{17\pi}{6},\ 3\beta^3=3,\ \beta=1$$
이다.
즉, $f(x)=6\pi x^3-9\pi x^2+\dfrac{\pi}{6}$, $f'(x)=18\pi x(x-1)$이다.
이때 $f(1)=-\dfrac{17\pi}{6}$이고 $\sin f(\alpha_2)=-1$, $\sin f(\alpha_5)=-\dfrac{1}{2}$이므로 조건 (나)를 만족시킨다.
$g(x)=\{2+\sin f(x)\}^{-1}$이므로 합성함수의 미분법에 의하여
$$g'(x)=-\frac{f'(x)\cos f(x)}{\{2+\sin f(x)\}^2}$$
이다.
$$f\left(-\frac{1}{2}\right)=-\frac{3\pi}{4}-\frac{9\pi}{4}+\frac{\pi}{6}=-\frac{17\pi}{6},\ f'\left(-\frac{1}{2}\right)=18\pi\times\left(-\frac{1}{2}\right)\times\left(-\frac{3}{2}\right)=\frac{27\pi}{2}$$
이고 $\sin\left(-\dfrac{17\pi}{6}\right)=-\dfrac{1}{2}$, $\cos\left(-\dfrac{17\pi}{6}\right)=-\dfrac{\sqrt{3}}{2}$이므로
$$g'\left(-\frac{1}{2}\right)=-\frac{\frac{27\pi}{2}\times\left(-\frac{\sqrt{3}}{2}\right)}{\left(\frac{3}{2}\right)^2}=\frac{27\sqrt{3}\pi}{4}\times\frac{4}{9}=3\sqrt{3}\pi$$
이다.
따라서 $a=3\sqrt{3}$이므로
$$a^2=27$$

정답 27
