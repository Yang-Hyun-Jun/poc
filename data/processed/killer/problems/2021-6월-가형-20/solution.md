20. 출제의도 : 원의 성질과 닮음을 이용하여 도형의 넓이의 공비를 구하고, 등비급수의 합을 구할 수 있는가?

정답풀이 :
삼각형 $\mathrm{AB_1C_1}$에서 코사인법칙에 의하여
$\overline{\mathrm{B_1C_1}}^2=3^2+2^2-2\times 3\times 2\times\cos\frac{\pi}{3}=7$
이므로 $\overline{\mathrm{B_1C_1}}=\sqrt{7}$이다.
선분 $\mathrm{AD_1}$이 $\angle\mathrm{B_1AC_1}$의 이등분선이므로
$\overline{\mathrm{B_1D_1}}:\overline{\mathrm{D_1C_1}}=\overline{\mathrm{AB_1}}:\overline{\mathrm{AC_1}}=3:2$
즉, $\overline{\mathrm{B_1D_1}}=\frac{3\sqrt{7}}{5}$이다.

색칠한 두 부분의 넓이를 한꺼번에 구하기 위해 두 활꼴을 비교하자.
네 점 $\mathrm{A}$, $\mathrm{B_2}$, $\mathrm{D_1}$, $\mathrm{C_1}$은 한 원 위에 있고, $\angle\mathrm{B_2AD_1}=\angle\mathrm{D_1AC_1}$이므로 두 원주각에 대한 현의 길이는 같다.
즉, $\overline{\mathrm{B_2D_1}}=\overline{\mathrm{D_1C_1}}$이므로 현 $\mathrm{B_2D_1}$과 호 $\mathrm{B_2D_1}$로 둘러싸인 활꼴과 현 $\mathrm{C_1D_1}$과 호 $\mathrm{C_1D_1}$로 둘러싸인 활꼴은 합동이다.
두 선분 $\mathrm{B_1B_2}$, $\mathrm{B_1D_1}$과 호 $\mathrm{B_2D_1}$로 둘러싸인 부분의 넓이는 삼각형 $\mathrm{B_1B_2D_1}$의 넓이에서 앞의 활꼴의 넓이를 뺀 것이므로, 그림 $R_1$에 색칠된 부분의 넓이는 삼각형 $\mathrm{B_1B_2D_1}$의 넓이와 같다.

사각형 $\mathrm{AB_2D_1C_1}$이 원에 내접하므로 한 외각의 크기는 그와 이웃하지 않는 내각의 크기와 같다.
즉, $\angle\mathrm{B_1B_2D_1}=\angle\mathrm{AC_1D_1}$이고 $\angle\mathrm{B_1}$은 공통이므로 삼각형 $\mathrm{B_1B_2D_1}$과 삼각형 $\mathrm{B_1C_1A}$는 닮음이다.
$\overline{\mathrm{B_1B_2}}:\overline{\mathrm{B_1C_1}}=\overline{\mathrm{B_1D_1}}:\overline{\mathrm{B_1A}}$에서
$\overline{\mathrm{B_1B_2}}\times 3=\frac{3\sqrt{7}}{5}\times\sqrt{7}$
$\overline{\mathrm{B_1B_2}}=\frac{7}{5}$
삼각형 $\mathrm{AB_1C_1}$의 넓이는
$\frac{1}{2}\times 3\times 2\times\sin\frac{\pi}{3}=\frac{3\sqrt{3}}{2}$
이고, 삼각형 $\mathrm{B_1B_2D_1}$과 삼각형 $\mathrm{B_1AC_1}$은 $\angle\mathrm{B_1}$을 공유하므로
$S_1=\frac{\overline{\mathrm{B_1B_2}}}{\overline{\mathrm{B_1A}}}\times\frac{\overline{\mathrm{B_1D_1}}}{\overline{\mathrm{B_1C_1}}}\times\frac{3\sqrt{3}}{2}$
$=\frac{7}{15}\times\frac{3}{5}\times\frac{3\sqrt{3}}{2}=\frac{21\sqrt{3}}{50}$

다음으로 그림 $R_{n}$과 $R_{n+1}$에서 새로 색칠되는 부분 사이의 닮음비를 구하자.
$\overline{\mathrm{AB_2}}=3-\frac{7}{5}=\frac{8}{5}$이고, 선분 $\mathrm{B_2C_2}$는 선분 $\mathrm{B_1C_1}$에 평행하므로 삼각형 $\mathrm{AB_2C_2}$와 삼각형 $\mathrm{AB_1C_1}$은 닮음이고 닮음비는
$\overline{\mathrm{AB_2}}:\overline{\mathrm{AB_1}}=\frac{8}{5}:3=8:15$
또한 점 $\mathrm{D_2}$는 $\angle\mathrm{B_2AC_2}$의 이등분선과 선분 $\mathrm{B_2C_2}$의 교점이므로 그림 $R_2$에 새로 색칠된 부분은 그림 $R_1$에 색칠된 부분과 닮음이고, 넓이의 비는 $8^2:15^2=64:225$이다.
같은 과정이 반복되므로 $n$번째에 새로 색칠되는 부분의 넓이는 첫째항이 $\frac{21\sqrt{3}}{50}$이고 공비가 $\frac{64}{225}$인 등비수열을 이룬다.
따라서
$\lim_{n\to\infty}S_n=\frac{\frac{21\sqrt{3}}{50}}{1-\frac{64}{225}}=\frac{21\sqrt{3}}{50}\times\frac{225}{161}=\frac{27\sqrt{3}}{46}$

정답 ①
