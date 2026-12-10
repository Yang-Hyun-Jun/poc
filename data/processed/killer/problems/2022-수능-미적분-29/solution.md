29. 출제의도 : 삼각함수를 이용하여 도형의 넓이를 나타내고 삼각함수의 극한을 구할 수 있는가?

정답풀이 :
먼저 $f(\theta)$를 $\theta$로 나타내자.
선분 $\mathrm{AB}$가 지름이므로 $\angle\mathrm{AQB}=\dfrac{\pi}{2}$이고
$$\overline{\mathrm{AQ}}=2\sin2\theta,\quad \overline{\mathrm{BQ}}=2\cos2\theta$$
이다.
삼각형 $\mathrm{ABR}$에서 $\angle\mathrm{ARB}=\pi-3\theta$이므로 사인법칙에 의하여
$$\overline{\mathrm{BR}}=\frac{2\sin\theta}{\sin3\theta}$$
이고
$$\overline{\mathrm{QR}}=2\cos2\theta-\frac{2\sin\theta}{\sin3\theta}$$
이다.
$f(\theta)$는 직각삼각형 $\mathrm{AQR}$의 넓이와 현 $\mathrm{AQ}$와 호 $\mathrm{AQ}$로 둘러싸인 활꼴의 넓이의 합이다.
선분 $\mathrm{AB}$의 중점을 $\mathrm{O}$라 하면 $\angle\mathrm{AOQ}=2\times\angle\mathrm{ABQ}=4\theta$이므로
$$f(\theta)=\frac12\times2\sin2\theta\times\left(2\cos2\theta-\frac{2\sin\theta}{\sin3\theta}\right)+\frac12(4\theta-\sin4\theta)$$
이다.
따라서
$$\lim_{\theta\to0+}\frac{f(\theta)}{\theta}=\lim_{\theta\to0+}\left\{\frac{2\sin2\theta}{\theta}\left(\cos2\theta-\frac{\sin\theta}{\sin3\theta}\right)+2-\frac{\sin4\theta}{2\theta}\right\}$$
$$=4\times\left(1-\frac13\right)+2-2=\frac83$$
이다.

다음으로 $g(\theta)$를 $\theta$로 나타내자.
정삼각형 $\mathrm{STU}$의 높이, 즉 선분 $\mathrm{UT}$와 선분 $\mathrm{AB}$ 사이의 거리를 $h$라 하면 한 변의 길이는 $\dfrac{2h}{\sqrt3}$이다.
점 $\mathrm{U}$에서 선분 $\mathrm{AB}$에 내린 수선의 발을 $\mathrm{U'}$, 점 $\mathrm{T}$에서 내린 수선의 발을 $\mathrm{T'}$이라 하면
$$\overline{\mathrm{AU'}}=\frac{h}{\tan\theta},\quad \overline{\mathrm{BT'}}=\frac{h}{\tan2\theta}$$
이고 $\overline{\mathrm{U'T'}}=\overline{\mathrm{UT}}$이므로
$$\frac{h}{\tan\theta}+\frac{2h}{\sqrt3}+\frac{h}{\tan2\theta}=2$$
이다.
즉,
$$h=\frac{2}{\dfrac{1}{\tan\theta}+\dfrac{1}{\tan2\theta}+\dfrac{2}{\sqrt3}}$$
이고
$$\lim_{\theta\to0+}\frac{h}{\theta}=\lim_{\theta\to0+}\frac{2}{\dfrac{\theta}{\tan\theta}+\dfrac{\theta}{\tan2\theta}+\dfrac{2\theta}{\sqrt3}}=\frac{2}{1+\frac12}=\frac43$$
이다.
$$g(\theta)=\frac{\sqrt3}{4}\times\left(\frac{2h}{\sqrt3}\right)^2=\frac{h^2}{\sqrt3}$$
이므로
$$\lim_{\theta\to0+}\frac{g(\theta)}{\theta^2}=\frac{1}{\sqrt3}\times\frac{16}{9}=\frac{16}{9\sqrt3}$$
이다.

따라서
$$\lim_{\theta\to0+}\frac{g(\theta)}{\theta\times f(\theta)}=\lim_{\theta\to0+}\frac{\dfrac{g(\theta)}{\theta^2}}{\dfrac{f(\theta)}{\theta}}=\frac{16}{9\sqrt3}\times\frac38=\frac{2}{3\sqrt3}=\frac29\sqrt3$$
이다.
$p=9$, $q=2$는 서로소이므로
$$p+q=11$$

정답 11
