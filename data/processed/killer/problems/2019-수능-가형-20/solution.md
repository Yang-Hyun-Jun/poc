20. 출제의도 : 곡선 밖의 점에서 그은 접선의 접점이 만족시키는 방정식과 탄젠트함수의 그래프를 이용하여 접점의 좌표에 대한 명제의 참, 거짓을 판단할 수 있는가?

정답풀이 :
곡선 $y=\sin x$ 위의 점 $(t,\ \sin t)$ $(t>0)$에서의 접선의 방정식은
$$y=\cos t\,(x-t)+\sin t$$
이다.
이 접선이 점 $\left(-\dfrac{\pi}{2},\ 0\right)$을 지나려면
$$0=\cos t\left(-\frac{\pi}{2}-t\right)+\sin t$$
$$\sin t=\left(t+\frac{\pi}{2}\right)\cos t \ \cdots\cdots ㉠$$
이어야 한다.
$\cos t=0$이면 ㉠에서 $\sin t=0$이 되어 $\sin^2 t+\cos^2 t=1$에 모순이므로 $\cos t\ne 0$이다.

ㄱ. ㉠의 양변을 $\cos a_n$으로 나누면
$$\tan a_n=a_n+\frac{\pi}{2}$$
이다. (참)

즉, $a_n$은 곡선 $y=\tan x$와 직선 $y=x+\dfrac{\pi}{2}$의 교점 중 $x>0$인 점의 $x$좌표를 작은 수부터 나열한 것이다.
$x>0$에서 $x+\dfrac{\pi}{2}>0$이므로 교점에서 $\tan x>0$이다.
$0<x<\dfrac{\pi}{2}$에서 $\tan x-x-\dfrac{\pi}{2}$는 $x=0$일 때 음수이고 $x$가 $\dfrac{\pi}{2}$에 가까워질 때 한없이 커지며, $(\tan x-x)'=\tan^2 x>0$이므로 교점이 하나 있다.
같은 방법으로 각 자연수 $k$에 대하여 구간 $\left(k\pi,\ k\pi+\dfrac{\pi}{2}\right)$에 교점이 하나씩 있고, 그 밖의 $x>0$에서는 $\tan x\le 0$이므로 교점이 없다.
[그림: 곡선 $y=\tan x$ $(x>0)$의 각 주기 부분과 직선 $y=x+\frac{\pi}{2}$. 교점의 $x$좌표 $a_1, a_2, a_3, \cdots$가 각각 $\left(0,\frac{\pi}{2}\right)$, $\left(\pi,\frac{3}{2}\pi\right)$, $\left(2\pi,\frac{5}{2}\pi\right)$, $\cdots$에 하나씩 있고, 점근선 $x=\frac{\pi}{2}, \frac{3}{2}\pi, \cdots$에 점점 가까워진다]
따라서
$$b_n=a_n-(n-1)\pi$$
라 하면 $0<b_n<\dfrac{\pi}{2}$이고, 탄젠트함수의 주기가 $\pi$이므로
$$\tan b_n=\tan a_n=a_n+\frac{\pi}{2}$$
이다. ⋯⋯ ㉡

ㄴ. $a_{n+2}>a_n$이므로 ㉡에서 $\tan b_{n+2}>\tan b_n$이다.
$0<x<\dfrac{\pi}{2}$에서 $\tan x$는 증가하므로 $b_{n+2}>b_n$이다.
따라서
$$\tan a_{n+2}-\tan a_n=a_{n+2}-a_n=2\pi+(b_{n+2}-b_n)>2\pi$$
이다. (참)

ㄷ. 주어진 부등식은 $a_{n+1}-a_n>a_{n+3}-a_{n+2}$와 같고
$$a_{n+1}-a_n=\pi+(b_{n+1}-b_n)$$
이므로 $b_{n+1}-b_n>b_{n+3}-b_{n+2}$임을 보이면 된다.
㉡에서 모든 자연수 $n$에 대하여
$$\tan b_{n+1}-\tan b_n=a_{n+1}-a_n>0 \ \cdots\cdots ㉢$$
이고, ㄴ과 같은 방법으로 $b_n<b_{n+1}<b_{n+2}<b_{n+3}$이다.
닫힌구간 $[b_n,\ b_{n+1}]$에서 함수 $\tan x$에 평균값 정리를 적용하면
$$\tan b_{n+1}-\tan b_n=\sec^2\xi_1\,(b_{n+1}-b_n)$$
인 $\xi_1$이 열린구간 $(b_n,\ b_{n+1})$에 존재하고, 같은 방법으로
$$\tan b_{n+3}-\tan b_{n+2}=\sec^2\xi_2\,(b_{n+3}-b_{n+2})$$
인 $\xi_2$가 열린구간 $(b_{n+2},\ b_{n+3})$에 존재한다.
$c=a_{n+1}-a_n$, $c'=a_{n+3}-a_{n+2}$라 하면 $b_{n+1}-b_n=c-\pi$, $b_{n+3}-b_{n+2}=c'-\pi$이므로 ㉢에 의하여
$$c=\sec^2\xi_1\,(c-\pi),\quad c'=\sec^2\xi_2\,(c'-\pi)$$
이다. 즉,
$$c=\frac{\pi\sec^2\xi_1}{\sec^2\xi_1-1}=\pi+\frac{\pi}{\tan^2\xi_1},\quad c'=\pi+\frac{\pi}{\tan^2\xi_2}$$
이다.
$0<\xi_1<b_{n+1}<b_{n+2}<\xi_2<\dfrac{\pi}{2}$이므로 $0<\tan\xi_1<\tan\xi_2$이고
$$c>c'$$
이다.
즉, $a_{n+1}-a_n>a_{n+3}-a_{n+2}$이므로
$$a_{n+1}+a_{n+2}>a_n+a_{n+3}$$
이다. (참)

이상에서 옳은 것은 ㄱ, ㄴ, ㄷ이다.

정답 ⑤
