14. 출제의도 : 사인법칙과 코사인법칙을 이용하여 삼각형의 외접원의 넓이를 구할 수 있는가?

정답풀이 :
점 P는 선분 BC의 중점이고 점 Q는 선분 BC를 $5:1$로 내분하므로 양수 $t$에 대하여
$$\overline{\mathrm{BC}}=6t,\quad \overline{\mathrm{BP}}=\overline{\mathrm{PC}}=3t,\quad \overline{\mathrm{BQ}}=5t,\quad \overline{\mathrm{QC}}=t$$
라 하자.
이때 $\overline{\mathrm{PQ}}=5t-3t=2t$이다.

먼저 삼각형 APQ에서 사인법칙을 이용하여 $t$의 값을 구하자.
삼각형 APQ에서 각 QAP의 대변은 선분 PQ, 각 APQ의 대변은 선분 AQ이므로 사인법칙에 의하여
$$\sin(\angle\mathrm{QAP}):\sin(\angle\mathrm{APQ})=\overline{\mathrm{PQ}}:\overline{\mathrm{AQ}}$$
이다.
주어진 조건에서
$$2t:3\sqrt{2}=\sqrt{2}:3$$
이므로
$$6t=6,\quad t=1$$
이다.
따라서 $\overline{\mathrm{BC}}=6$, $\overline{\mathrm{BQ}}=5$이다.

다음으로 삼각형 ABQ에서 코사인법칙을 이용하여 $\cos B$의 값을 구하자.
$$\cos B=\frac{\overline{\mathrm{AB}}^2+\overline{\mathrm{BQ}}^2-\overline{\mathrm{AQ}}^2}{2\times\overline{\mathrm{AB}}\times\overline{\mathrm{BQ}}}$$
$$=\frac{28+25-18}{2\times 2\sqrt{7}\times 5}$$
$$=\frac{35}{20\sqrt{7}}=\frac{\sqrt{7}}{4}$$
$0<B<\pi$이므로
$$\sin B=\sqrt{1-\frac{7}{16}}=\frac{3}{4}$$
이다.

삼각형 ABC에서 코사인법칙에 의하여
$$\overline{\mathrm{AC}}^2=\overline{\mathrm{AB}}^2+\overline{\mathrm{BC}}^2-2\times\overline{\mathrm{AB}}\times\overline{\mathrm{BC}}\times\cos B$$
$$=28+36-2\times 2\sqrt{7}\times 6\times\frac{\sqrt{7}}{4}$$
$$=64-42=22$$
이므로 $\overline{\mathrm{AC}}=\sqrt{22}$이다.

삼각형 ABC의 외접원의 반지름의 길이를 $R$라 하면 사인법칙에 의하여
$$2R=\frac{\overline{\mathrm{AC}}}{\sin B}=\frac{\sqrt{22}}{\frac{3}{4}}=\frac{4\sqrt{22}}{3}$$
이므로
$$R=\frac{2\sqrt{22}}{3},\quad R^2=\frac{88}{9}$$
이다.
따라서 삼각형 ABC의 외접원의 넓이는
$$\pi R^2=\frac{88}{9}\pi$$

정답 ②
