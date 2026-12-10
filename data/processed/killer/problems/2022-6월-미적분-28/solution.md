28. 출제의도 : 삼각함수의 극한과 각의 이등분선의 성질을 이용하여 도형의 넓이에 대한 극한값을 구할 수 있는가?

정답풀이 :
$\overline{\mathrm{OA}}=\overline{\mathrm{OP}}=1$이므로 삼각형 $\mathrm{OAP}$는 이등변삼각형이고 $\angle\mathrm{OPA}=\theta$, $\angle\mathrm{POB}=2\theta$이다.
$f(\theta)=\dfrac{1}{2}\times 1\times 1\times\sin(\pi-2\theta)=\dfrac{1}{2}\sin 2\theta$
직선 $\mathrm{AP}$가 점 $\mathrm{B}$를 지나고 선분 $\mathrm{AB}$에 수직인 직선과 만나는 점을 $\mathrm{S}$라 하자.
직각삼각형 $\mathrm{OBQ}$, $\mathrm{ABS}$에서
$\overline{\mathrm{OQ}}=\dfrac{1}{\cos 2\theta},\quad \overline{\mathrm{BQ}}=\tan 2\theta,\quad \overline{\mathrm{BS}}=2\tan\theta$
$\tan 2\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}>2\tan\theta$이므로 점 $\mathrm{S}$는 선분 $\mathrm{BQ}$ 위에 있다.
$\overline{\mathrm{QP}}=\dfrac{1}{\cos 2\theta}-1,\quad \overline{\mathrm{QS}}=\tan 2\theta-2\tan\theta$

$g(\theta)$를 구하기 위해 삼각형 $\mathrm{PQS}$에서 $\angle\mathrm{PQS}$의 이등분선이 변 $\mathrm{PS}$와 만나는 점이 $\mathrm{R}$임을 이용하자.
각의 이등분선의 성질에 의하여 $\overline{\mathrm{PR}}:\overline{\mathrm{RS}}=\overline{\mathrm{QP}}:\overline{\mathrm{QS}}$이므로
$g(\theta)=(\text{삼각형 PQS의 넓이})\times\dfrac{\overline{\mathrm{QP}}}{\overline{\mathrm{QP}}+\overline{\mathrm{QS}}}$
이다.
점 $\mathrm{P}$와 직선 $\mathrm{BQ}$ 사이의 거리는 $1-\cos 2\theta$이므로
$(\text{삼각형 PQS의 넓이})=\dfrac{1}{2}(\tan 2\theta-2\tan\theta)(1-\cos 2\theta)$

각 길이를 $\theta$의 거듭제곱과 비교하자.
$1-\cos 2\theta=2\sin^2\theta$이므로 $\lim\limits_{\theta\to 0+}\dfrac{1-\cos 2\theta}{\theta^2}=2$
$\overline{\mathrm{QP}}=\dfrac{1-\cos 2\theta}{\cos 2\theta}$이므로 $\lim\limits_{\theta\to 0+}\dfrac{\overline{\mathrm{QP}}}{\theta^2}=2$
$\tan 2\theta-2\tan\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}-2\tan\theta=\dfrac{2\tan^3\theta}{1-\tan^2\theta}$이므로 $\lim\limits_{\theta\to 0+}\dfrac{\overline{\mathrm{QS}}}{\theta^3}=2$
따라서
$\lim\limits_{\theta\to 0+}\dfrac{\overline{\mathrm{QP}}}{\overline{\mathrm{QP}}+\overline{\mathrm{QS}}}=\lim\limits_{\theta\to 0+}\dfrac{\dfrac{\overline{\mathrm{QP}}}{\theta^2}}{\dfrac{\overline{\mathrm{QP}}}{\theta^2}+\theta\times\dfrac{\overline{\mathrm{QS}}}{\theta^3}}=\dfrac{2}{2+0}=1$
$\lim\limits_{\theta\to 0+}\dfrac{g(\theta)}{\theta^5}=\dfrac{1}{2}\times 2\times 2\times 1=2$
또한 $\lim\limits_{\theta\to 0+}\dfrac{f(\theta)}{\theta}=\lim\limits_{\theta\to 0+}\dfrac{\sin 2\theta}{2\theta}=1$이므로
$\lim\limits_{\theta\to 0+}\dfrac{g(\theta)}{\theta^4\times f(\theta)}=\lim\limits_{\theta\to 0+}\dfrac{\dfrac{g(\theta)}{\theta^5}}{\dfrac{f(\theta)}{\theta}}=\dfrac{2}{1}=2$

정답 ①
