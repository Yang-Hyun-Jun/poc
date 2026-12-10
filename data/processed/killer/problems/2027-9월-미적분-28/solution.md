28. 출제의도 : 도형의 넓이와 각의 크기를 한 변수로 나타내고 매개변수로 나타낸 함수의 미분법을 이용하여 미분계수를 구할 수 있는가?

정답풀이 :
$\angle\mathrm{POA}=\theta$, $\angle\mathrm{OAP}=\varphi$라 하자.
$t$와 $f(t)$를 모두 $\theta$에 대한 식으로 나타낸 뒤 $f'(t)=\frac{df/d\theta}{dt/d\theta}$를 이용하자.

넓이 $t$는 삼각형 $\mathrm{OAP}$의 넓이에서 부채꼴 $\mathrm{OBP}$의 넓이를 뺀 것이므로
$$t=\frac{1}{2}\times 2\times 5\times\sin\theta-\frac{1}{2}\times 2^2\times\theta=5\sin\theta-2\theta$$
$$\frac{dt}{d\theta}=5\cos\theta-2$$ ⋯⋯ ㉠
이다.

$\angle\mathrm{OPQ}$는 삼각형 $\mathrm{OAP}$의 꼭짓점 P에서의 외각이므로
$f(t)=\theta+\varphi$
이다.
점 O를 원점, 반직선 OA를 $x$축의 양의 방향으로 하는 좌표평면에서 $\mathrm{P}(2\cos\theta,\ 2\sin\theta)$, $\mathrm{A}(5,\ 0)$이므로
$$\tan\varphi=\frac{2\sin\theta}{5-2\cos\theta}$$
이다.
탄젠트함수의 덧셈정리에 의하여
$$\tan f(t)=\frac{\tan\theta+\tan\varphi}{1-\tan\theta\tan\varphi}=\frac{\sin\theta(5-2\cos\theta)+2\sin\theta\cos\theta}{\cos\theta(5-2\cos\theta)-2\sin^2\theta}=\frac{5\sin\theta}{5\cos\theta-2}$$ ⋯⋯ ㉡
이다.
이때 직선 AP가 원과 서로 다른 두 점에서 만나고 $\overline{\mathrm{AP}}<\overline{\mathrm{AQ}}$이므로, 점 P는 점 A에서 원에 그은 접선의 접점보다 점 B 쪽에 있다.
접점에서는 $\cos\theta=\frac{2}{5}$이므로 $5\cos\theta-2>0$이고, ㉠에서 $\theta$가 증가하면 $t$도 증가한다.

$\tan f(k)=\frac{3}{2}$일 때의 $\theta$의 값을 구하자.
㉡에서 $\frac{5\sin\theta}{5\cos\theta-2}=\frac{3}{2}$이므로
$\sin\theta=\frac{3}{10}(5\cos\theta-2)$
이다.
$\sin^2\theta+\cos^2\theta=1$에 대입하여 정리하면
$$325\cos^2\theta-180\cos\theta-64=0$$
$$(5\cos\theta-4)(65\cos\theta+16)=0$$
$5\cos\theta-2>0$이므로 $\cos\theta=\frac{4}{5}$이고, $\sin\theta=\frac{3}{10}\times 2=\frac{3}{5}>0$이다.

㉡의 양변을 $\theta$에 대하여 미분하면
$$\sec^2 f(t)\times\frac{df}{d\theta}=\frac{5\cos\theta(5\cos\theta-2)+25\sin^2\theta}{(5\cos\theta-2)^2}=\frac{25-10\cos\theta}{(5\cos\theta-2)^2}$$
이다.
$\cos\theta=\frac{4}{5}$일 때 $5\cos\theta-2=2$, $25-10\cos\theta=17$이고
$\sec^2 f(k)=1+\tan^2 f(k)=1+\frac{9}{4}=\frac{13}{4}$
이므로
$$\frac{13}{4}\times\frac{df}{d\theta}=\frac{17}{4},\quad \frac{df}{d\theta}=\frac{17}{13}$$
이다.
또 ㉠에서 $\frac{dt}{d\theta}=5\times\frac{4}{5}-2=2$이다.
따라서
$$f'(k)=\frac{\frac{df}{d\theta}}{\frac{dt}{d\theta}}=\frac{17}{13}\times\frac{1}{2}=\frac{17}{26}$$

정답 ④
