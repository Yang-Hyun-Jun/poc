28. 출제의도 : 원의 성질을 이용하여 도형의 넓이를 삼각함수로 나타내고 삼각함수의 극한을 이용하여 극한값을 구할 수 있는가?

정답풀이 :
원주각과 중심각의 관계에 의하여 $\angle\mathrm{POB}=2\angle\mathrm{PAB}=2\theta$이므로
$f(\theta)=\dfrac{1}{2}\times1\times1\times\sin2\theta=\dfrac{1}{2}\sin2\theta$

$\overline{\mathrm{PB}}=\overline{\mathrm{QC}}$이므로 두 현에 대한 중심각의 크기가 같고 $\angle\mathrm{QOC}=2\theta$이다.
따라서 $\angle\mathrm{QAC}=\theta=\angle\mathrm{PAB}$이고, $\angle\mathrm{CAB}=\dfrac{\pi}{4}$이므로
$\angle\mathrm{QCA}=\angle\mathrm{QOA}\times\dfrac{1}{2}=\left(\dfrac{\pi}{2}-2\theta\right)\times\dfrac{1}{2}=\dfrac{\pi}{4}-\theta$
이다. 한편 $\angle\mathrm{CAP}=\dfrac{\pi}{4}-\theta$이므로 엇각의 크기가 같아 $\mathrm{QC}\parallel\mathrm{AP}$이다.
즉, 사각형 CQRS는 $\overline{\mathrm{QC}}\parallel\overline{\mathrm{RS}}$이고 $\overline{\mathrm{QR}}$이 두 변에 수직인 사다리꼴이다.

사다리꼴의 각 변의 길이를 구해 보자.
$\overline{\mathrm{QC}}=\overline{\mathrm{PB}}=2\sin\theta$
직각삼각형 AOS에서 $\overline{\mathrm{OS}}=\tan\theta$, $\overline{\mathrm{AS}}=\dfrac{1}{\cos\theta}$이다.
점 C에서 직선 AP에 내린 수선의 발을 T라 하면 $\angle\mathrm{CST}=\angle\mathrm{ASO}=\dfrac{\pi}{2}-\theta$이고 $\overline{\mathrm{CS}}=1-\tan\theta$이므로
$\overline{\mathrm{QR}}=\overline{\mathrm{CT}}=(1-\tan\theta)\cos\theta=\cos\theta-\sin\theta$
$\overline{\mathrm{ST}}=(1-\tan\theta)\sin\theta$
사각형 QRTC는 직사각형이므로 $\overline{\mathrm{RT}}=\overline{\mathrm{QC}}=2\sin\theta$이고
$\overline{\mathrm{RS}}=\overline{\mathrm{RT}}-\overline{\mathrm{ST}}=2\sin\theta-\sin\theta+\sin\theta\tan\theta=\sin\theta+\sin\theta\tan\theta$
따라서
$g(\theta)=\dfrac{1}{2}(\overline{\mathrm{QC}}+\overline{\mathrm{RS}})\times\overline{\mathrm{QR}}$
$=\dfrac{1}{2}(3\sin\theta+\sin\theta\tan\theta)(\cos\theta-\sin\theta)$

이제 $3f(\theta)-2g(\theta)$를 정리하자.
$3f(\theta)=\dfrac{3}{2}\sin2\theta=3\sin\theta\cos\theta$
$2g(\theta)=3\sin\theta\cos\theta-3\sin^2\theta+\sin^2\theta-\sin^2\theta\tan\theta$
이므로
$3f(\theta)-2g(\theta)=2\sin^2\theta+\sin^2\theta\tan\theta$
따라서
$\lim_{\theta\to0+}\dfrac{3f(\theta)-2g(\theta)}{\theta^2}=\lim_{\theta\to0+}\left(\dfrac{\sin\theta}{\theta}\right)^2(2+\tan\theta)=1\times2=2$

정답 ②
