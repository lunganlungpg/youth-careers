# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthcareers`](../src/youthcareers). The interactive page uses the same formulas.

1. [What does a gap of 19% mean?](#1-what-does-a-gap-of-19-mean)
2. [Net change and churn](#2-net-change-and-churn)
3. [How sure is a percentage?](#3-how-sure-is-a-percentage)
4. [Do two groups differ?](#4-do-two-groups-differ)
5. [Limits](#5-limits)

## 1. What does a gap of 19% mean?

Let employment of a group go from $`a_0`$ to $`a_1`$, and that of a comparison group from $`b_0`$ to $`b_1`$. The **relative gap** is

```math
g = \frac{a_1 / a_0}{b_1 / b_0} - 1 .
```

It says how far the first group is from where it would be, had it kept pace with the second.

![Jobs expected by 2032, and ways to get a gap of 19%](../figures/jobs_and_gap.svg)

*Right: the three points are examples. The study gives the gap, not these numbers.*

A gap of −19% is possible with 11% fewer jobs in one group and 10% more in the other, or with no loss at all if the other group grew by 23%. It is **not** the statement that AI removed 19% of the jobs. The authors call their results early and descriptive, not causal, and say that the gap comes mainly from fewer new hires.

## 2. Net change and churn

With $`C`$ jobs created and $`D`$ displaced out of $`E`$, the net change is $`(C-D)/E`$ and the churn $`(C+D)/E`$. For the forecast to 2032, 217 and 128 million give a net gain of 89 million jobs. The report calls this 6% of today's employment, which means that it covers about 1.5 billion jobs, not all jobs in the world. The churn is 23%. A small net change can hide a large churn, and people who lose a job are often not those who get the new one.

## 3. How sure is a percentage?

Of $`n`$ people who answer, a share $`\hat p`$ says yes. Assume a simple random sample. The **Wilson interval** contains every true share $`p`$ for which this result is not surprising:

```math
(\hat p - p)^2 \le z^2 \, \frac{p(1-p)}{n}, \qquad z = 1.96 \text{ for } 95\%.
```

Solving the quadratic equation gives

```math
\frac{1}{1 + z^2/n} \left( \hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} \right).
```

It stays between 0 and 1 and works for small samples. Real surveys use weights and quotas. Their **design effect** $`d`$ makes them only as precise as a random sample of $`n/d`$ people. Reports seldom give it, so the intervals here use $`d = 1`$ and are a lower limit of the uncertainty.

![Shares with 95% intervals](../figures/margins.svg)

*With 8,000 or more answers, chance hardly matters. What remains is who was asked and by whom: upGrad, for example, sells training courses.*

## 4. Do two groups differ?

Two separate groups gave the shares $`p_1`$ and $`p_2`$, with Wilson intervals $`(l_1, u_1)`$ and $`(l_2, u_2)`$. **Newcombe's interval** for the difference $`p_1 - p_2`$ is

```math
\left( d - \sqrt{(p_1 - l_1)^2 + (u_2 - p_2)^2}, \;\; d + \sqrt{(u_1 - p_1)^2 + (p_2 - l_2)^2} \right), \qquad d = p_1 - p_2.
```

If it contains zero, the data do not show which group is higher. The groups must consist of different people: two answers to the same question from the same people cannot be compared this way.

**Example.** 25% of 14,384 Gen Z and 21% of 8,211 Millennials prefer fast promotions. The interval is 2.9 to 5.1 points. The difference is real, but three quarters of both groups gave the other answer.

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- The job numbers for 2032 are what large employers expect, not a forecast from data.
- Wishes in a survey are not decisions in life.
