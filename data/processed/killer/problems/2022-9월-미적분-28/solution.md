28. 출제의도 : 원의 성질과 삼각함수를 이용하여 선분의 길이를 $\theta$에 대한 식으로 나타내고 정적분의 값을 구할 수 있는가?

정답풀이 :
선분 BP의 길이와 선분 BR의 길이를 각각 $\theta$로 나타내어 $f(\theta)$를 구하자.
원 $C$에서 호 BP에 대한 원주각이 $\angle\mathrm{PAB}=\theta$이므로 중심각은
$$\angle\mathrm{POB}=2\theta$$
이다.
삼각형 OBP는 $\overline{\mathrm{OB}}=\overline{\mathrm{OP}}=2$인 이등변삼각형이므로
$$\angle\mathrm{OBP}=\frac{\pi-2\theta}{2}=\frac{\pi}{2}-\theta$$
이고, 점 O에서 선분 BP에 내린 수선의 발은 선분 BP의 중점이므로
$$\overline{\mathrm{BP}}=2\times 2\cos\left(\frac{\pi}{2}-\theta\right)=4\sin\theta$$
이다.
한편, 점 Q$(0,\ 2\cos\theta)$는 $y$축 위에 있고 $\overline{\mathrm{BQ}}=2\cos\theta+2$이다.
직선 BQ는 $y$축이므로 $\angle\mathrm{QBR}=\angle\mathrm{OBP}=\dfrac{\pi}{2}-\theta$이고, 삼각형 QBR는 $\angle\mathrm{QRB}=\dfrac{\pi}{2}$인 직각삼각형이므로
$$\overline{\mathrm{BR}}=\overline{\mathrm{BQ}}\cos\left(\frac{\pi}{2}-\theta\right)=2\sin\theta\,(1+\cos\theta)$$
이다.
[그림: 원 $C$, 점 A, B, P와 직선 BP. $y$축 위의 점 Q$(0, 2\cos\theta)$에서 직선 BP에 내린 수선의 발 R가 선분 BP 위에 있고, $\angle\mathrm{OBP}=\frac{\pi}{2}-\theta$로 표시]
$1+\cos\theta<2$이므로 $\overline{\mathrm{BR}}<\overline{\mathrm{BP}}$이고, 점 R는 선분 BP 위에 있다.
따라서
$$f(\theta)=\overline{\mathrm{BP}}-\overline{\mathrm{BR}}=4\sin\theta-2\sin\theta-2\sin\theta\cos\theta=2\sin\theta-\sin 2\theta$$
이다.
그러므로
$$\int_{\frac{\pi}{6}}^{\frac{\pi}{3}}f(\theta)\,d\theta=\left[-2\cos\theta+\frac{1}{2}\cos 2\theta\right]_{\frac{\pi}{6}}^{\frac{\pi}{3}}$$
$$=\left(-1-\frac{1}{4}\right)-\left(-\sqrt{3}+\frac{1}{4}\right)$$
$$=\sqrt{3}-\frac{3}{2}=\frac{2\sqrt{3}-3}{2}$$

정답 ①
