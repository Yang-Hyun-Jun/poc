20. 출제의도 : 삼각함수의 극한을 이용하여 도형의 넓이에 대한 극한값을 구할 수 있는가?

정답풀이 :
$\overline{\mathrm{OP}}=1$이므로 $\overline{\mathrm{OH}}=\cos\theta$, $\overline{\mathrm{PH}}=\sin\theta$이고
$$f(\theta)=\frac12\sin\theta\cos\theta$$
직선 PQ는 점 P에서 호에 접하므로 $\angle\mathrm{OPQ}=\frac\pi2$이다.
직각삼각형 OPQ에서 $\overline{\mathrm{OQ}}=\frac{1}{\cos\theta}$이므로
$$\overline{\mathrm{QA}}=\frac1{\cos\theta}-1=\frac{1-\cos\theta}{\cos\theta}$$
또 $\angle\mathrm{RQA}=\angle\mathrm{PQO}=\frac\pi2-\theta$이므로 부채꼴 QRA의 넓이는
$$g(\theta)=\frac12\left(\frac{1-\cos\theta}{\cos\theta}\right)^2\left(\frac\pi2-\theta\right)$$
$\sqrt{g(\theta)}$를 $\theta\to0+$에서 극한값이 알려진 꼴로 바꾸기 위해 $1-\cos\theta=\frac{\sin^2\theta}{1+\cos\theta}$를 이용하면
$$\sqrt{g(\theta)}=\frac{\sin^2\theta}{\cos\theta(1+\cos\theta)}\sqrt{\frac12\left(\frac\pi2-\theta\right)}$$
따라서
$$\begin{aligned}\lim_{\theta\to0+}\frac{\sqrt{g(\theta)}}{\theta\times f(\theta)}&=\lim_{\theta\to0+}\frac{\frac{\sin^2\theta}{\cos\theta(1+\cos\theta)}\sqrt{\frac12\left(\frac\pi2-\theta\right)}}{\frac12\theta\sin\theta\cos\theta}\\&=\lim_{\theta\to0+}\left\{\frac{\sin\theta}{\theta}\times\frac{2}{\cos^2\theta(1+\cos\theta)}\times\sqrt{\frac12\left(\frac\pi2-\theta\right)}\right\}\\&=1\times\frac{2}{2}\times\frac{\sqrt\pi}{2}=\frac{\sqrt\pi}{2}\end{aligned}$$

정답 ④
