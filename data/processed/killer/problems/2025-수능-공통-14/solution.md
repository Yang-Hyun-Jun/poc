14. 출제의도 : 사인법칙과 코사인법칙을 이용하여 삼각형의 넓이의 최댓값을 구할 수 있는가?

정답풀이 :
$\overline{\mathrm{AD}}=3t$, $\overline{\mathrm{DB}}=2t$ ($t>0$)라 하면 $\overline{\mathrm{AB}}=5t$이고, 점 E는 원 $O$ 위의 점이므로 $\overline{\mathrm{AE}}=\overline{\mathrm{AD}}=3t$이다.
삼각형 ADE와 삼각형 ABC의 넓이의 비가 $9:35$이므로
$$\frac{\frac{1}{2}\times3t\times3t\times\sin A}{\frac{1}{2}\times5t\times\overline{\mathrm{AC}}\times\sin A}=\frac{9t}{5\,\overline{\mathrm{AC}}}=\frac{9}{35}$$
에서 $\overline{\mathrm{AC}}=7t$이다.
또 사인법칙에 의하여 $\overline{\mathrm{BC}}:\overline{\mathrm{AB}}=\sin A:\sin C=8:5$이므로 $\overline{\mathrm{BC}}=8t$이다.
이때 $\overline{\mathrm{AB}}=5t<\overline{\mathrm{AC}}=7t$이므로 조건을 만족시킨다.
코사인법칙에 의하여
$$\cos A=\frac{(5t)^2+(7t)^2-(8t)^2}{2\times5t\times7t}=\frac{10t^2}{70t^2}=\frac{1}{7}$$
이고 $0<A<\pi$이므로
$$\sin A=\sqrt{1-\frac{1}{49}}=\frac{4\sqrt{3}}{7}$$
이다.
삼각형 ABC의 외접원의 반지름의 길이가 $7$이므로 사인법칙에 의하여
$$\frac{8t}{\sin A}=2\times7,\ 8t=14\times\frac{4\sqrt{3}}{7}=8\sqrt{3}$$
에서 $t=\sqrt{3}$이다.
즉, $\overline{\mathrm{AB}}=5\sqrt{3}$, $\overline{\mathrm{AC}}=7\sqrt{3}$, $\overline{\mathrm{BC}}=8\sqrt{3}$이고 원 $O$의 반지름의 길이는 $3\sqrt{3}$이다.
삼각형 PBC의 넓이가 최대가 되려면 점 P와 직선 BC 사이의 거리가 최대이어야 한다.
점 A에서 직선 BC까지의 거리를 $h$라 하면 삼각형 ABC의 넓이는
$$\frac{1}{2}\times5\sqrt{3}\times7\sqrt{3}\times\frac{4\sqrt{3}}{7}=30\sqrt{3}$$
이므로
$$\frac{1}{2}\times8\sqrt{3}\times h=30\sqrt{3},\ h=\frac{15}{2}$$
이다.
원 $O$ 위의 점 P와 직선 BC 사이의 거리의 최댓값은 원의 중심 A에서 직선 BC까지의 거리에 반지름의 길이를 더한 값이므로
$$\frac{15}{2}+3\sqrt{3}$$
이다.
이 값은 점 A를 지나고 직선 BC에 수직인 직선이 원 $O$와 만나는 두 점 중 직선 BC에서 먼 쪽의 점을 P로 잡을 때 얻어진다.
따라서 삼각형 PBC의 넓이의 최댓값은
$$\frac{1}{2}\times8\sqrt{3}\times\left(\frac{15}{2}+3\sqrt{3}\right)=30\sqrt{3}+36$$

정답 ④
