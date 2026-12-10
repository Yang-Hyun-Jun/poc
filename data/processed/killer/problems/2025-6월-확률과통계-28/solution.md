28. 출제의도 : 조건부확률을 이용하여 시행을 반복한 후의 확률을 구할 수 있는가?

정답풀이 :
앞면이 보이는 동전의 개수를 $h$라 하자.
한 번의 시행에서 앞면이 보이는 동전을 택하면 $h$가 $1$ 줄고, 뒷면이 보이는 동전을 택하면 $h$가 $1$ 늘어난다.
즉, $h$개의 동전이 앞면일 때
$h$가 $h-1$이 될 확률은 $\dfrac{h}{4}$, $h+1$이 될 확률은 $\dfrac{4-h}{4}$
이다.
처음에 $h=3$이고 시행마다 $h$의 홀짝이 바뀌므로 5번 시행한 후 $h$는 짝수, 즉 $0$, $2$, $4$ 중 하나이다.
4개의 동전이 모두 같은 면인 사건은 $h=0$ 또는 $h=4$인 사건이므로, 각 시행 후 $h$의 값에 대한 확률을 차례로 구하자.

1번 시행 후
$\mathrm{P}(h=2)=\dfrac{3}{4}$, $\mathrm{P}(h=4)=\dfrac{1}{4}$
2번 시행 후
$\mathrm{P}(h=1)=\dfrac{3}{4}\times\dfrac{2}{4}=\dfrac{3}{8}$
$\mathrm{P}(h=3)=\dfrac{3}{4}\times\dfrac{2}{4}+\dfrac{1}{4}\times1=\dfrac{5}{8}$
3번 시행 후
$\mathrm{P}(h=0)=\dfrac{3}{8}\times\dfrac{1}{4}=\dfrac{3}{32}$
$\mathrm{P}(h=2)=\dfrac{3}{8}\times\dfrac{3}{4}+\dfrac{5}{8}\times\dfrac{3}{4}=\dfrac{24}{32}$
$\mathrm{P}(h=4)=\dfrac{5}{8}\times\dfrac{1}{4}=\dfrac{5}{32}$
4번 시행 후
$\mathrm{P}(h=1)=\dfrac{3}{32}\times1+\dfrac{24}{32}\times\dfrac{2}{4}=\dfrac{15}{32}$
$\mathrm{P}(h=3)=\dfrac{24}{32}\times\dfrac{2}{4}+\dfrac{5}{32}\times1=\dfrac{17}{32}$
5번 시행 후
$\mathrm{P}(h=0)=\dfrac{15}{32}\times\dfrac{1}{4}=\dfrac{15}{128}$
$\mathrm{P}(h=4)=\dfrac{17}{32}\times\dfrac{1}{4}=\dfrac{17}{128}$

4개의 동전이 모두 같은 면이 보이는 사건을 $A$, 모두 앞면이 보이는 사건을 $B$라 하면
$\mathrm{P}(A)=\dfrac{15}{128}+\dfrac{17}{128}=\dfrac{32}{128}$, $\mathrm{P}(A\cap B)=\dfrac{17}{128}$
따라서 구하는 확률은
$\mathrm{P}(B\mid A)=\dfrac{\mathrm{P}(A\cap B)}{\mathrm{P}(A)}=\dfrac{17}{32}$

정답 ①
