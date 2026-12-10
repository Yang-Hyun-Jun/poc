20. 출제의도 : 함수의 극값과 탄젠트함수의 그래프, 평균값 정리를 이용하여 명제의 참, 거짓을 판단할 수 있는가?

정답풀이 :
$f'(x)=-\sin x+2\sin x+2x\cos x=\sin x+2x\cos x$
극값을 갖는 점을 찾기 위해 $f'(x)=0$인 $x$를 살펴보자.
$\cos x=0$이면 $\sin x=\pm 1$이므로 $f'(x)\ne 0$이다.
따라서 $\cos x\ne 0$이고 $f'(x)=0$에서
$\tan x=-2x$ ⋯⋯ ㉠
$x>0$이므로 $\tan x<0$이어야 하고, $x$는 구간 $\left(\dfrac{\pi}{2},\ \pi\right)$ 또는 $\left(\dfrac{3}{2}\pi,\ 2\pi\right)$에 있다.
각 구간에서 $y=\tan x$는 증가하고 $y=-2x$는 감소하므로 ㉠의 실근은 각 구간에 하나씩 있다.
[그림: 구간 $(0,\ 2\pi)$에서 $y=\tan x$의 그래프와 직선 $y=-2x$. 두 그래프가 $\left(\dfrac{\pi}{2},\ \pi\right)$에서 $x=\alpha$, $\left(\dfrac{3}{2}\pi,\ 2\pi\right)$에서 $x=\beta$로 만나고, $x=\alpha+\pi$를 점선으로 표시]
이 두 실근의 좌우에서 $f'(x)$의 부호가 바뀌므로
$\dfrac{\pi}{2}<\alpha<\pi,\quad \dfrac{3}{2}\pi<\beta<2\pi,\quad \tan\alpha=-2\alpha,\quad \tan\beta=-2\beta$
이다.

ㄱ. 탄젠트함수의 주기는 $\pi$이므로
  $\tan(\alpha+\pi)=\tan\alpha=-2\alpha$ (참)
ㄴ. $\beta$와 $\alpha+\pi$의 크기를 비교하자.
  $\alpha+\pi$와 $\beta$는 모두 구간 $\left(\dfrac{3}{2}\pi,\ 2\pi\right)$에 있다.
  $k(x)=\tan x+2x$라 하면 $k(x)$는 이 구간에서 증가하고 $k(\beta)=0$이다.
  $k(\alpha+\pi)=-2\alpha+2(\alpha+\pi)=2\pi>0$
  이므로 $\beta<\alpha+\pi$이다.
  $g'(x)=\sec^2 x=1+\tan^2 x$이므로
  $g'(\alpha+\pi)=1+4\alpha^2,\quad g'(\beta)=1+4\beta^2$
  이고 $0<\alpha<\beta$이므로 $g'(\alpha+\pi)<g'(\beta)$이다. (참)
ㄷ. ㄱ에서
  $\tan(\alpha+\pi)-\tan\beta=-2\alpha+2\beta=2(\beta-\alpha)$
  이므로
  $\dfrac{2(\beta-\alpha)}{\alpha+\pi-\beta}=\dfrac{g(\alpha+\pi)-g(\beta)}{(\alpha+\pi)-\beta}$
  이다.
  함수 $g(x)=\tan x$는 닫힌구간 $[\beta,\ \alpha+\pi]$에서 연속이고 열린구간 $(\beta,\ \alpha+\pi)$에서 미분가능하므로 평균값 정리에 의하여
  $\dfrac{g(\alpha+\pi)-g(\beta)}{(\alpha+\pi)-\beta}=g'(c)=\sec^2 c$
  인 $c$가 열린구간 $(\beta,\ \alpha+\pi)$에 존재한다.
  구간 $\left(\dfrac{3}{2}\pi,\ 2\pi\right)$에서 $\cos x$는 $0<\cos x<1$이고 증가하므로 $\sec^2 x$는 감소한다.
  $c<\alpha+\pi$이므로
  $\sec^2 c>\sec^2(\alpha+\pi)=\sec^2\alpha$
  따라서 $\dfrac{2(\beta-\alpha)}{\alpha+\pi-\beta}>\sec^2\alpha$이다. (거짓)

이상에서 옳은 것은 ㄱ, ㄴ이다.

정답 ③
