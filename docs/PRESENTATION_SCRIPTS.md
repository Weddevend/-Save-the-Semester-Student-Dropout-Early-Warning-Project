# INF 321. Репетиция на 12 минут

Время включает демонстрацию графиков и переходы. Вступление и статистику могут передать соответствующим участникам. Английский текст служит основой рассказа. Раскройте каждый график по подсказкам и проверьте длительность с таймером.

## Dimash, slides 1–6, 0–4 min

**1–2.** Imagine it is the first week of university. Advisors have 150 appointments and no semester grades. Who should they invite? We ask how much we can predict today, what changes when we see the academic record, and how to turn the ranking into a useful conversation. We also ask how much of the pattern appears to involve financial difficulties.

Поставьте аудиторию на место куратора. Объясните разницу между ранним решением и поздним анализом.

**3–4.** Look at the middle bar. Of 3,539 students in our local training file, 1,137 dropped out. The smallest group is still enrolled. We keep them separate because their outcome remains unresolved. Always guessing Graduate would get about half the answers right, while missing every dropout. That is why we calculate F1 for each class and give each an equal vote. On the next plot, notice that some students left despite good grades. Late payments also coincide with much higher dropout, but we cannot tell which came first.

Покажите counts.png и grades.png. По просьбе преподавателя выведите 0,222 из F1 выпускников.

**5–6.** We held out 708 students. Inside the remaining 2,831 records, we reused the same ten folds. Each pipeline learned its scales and category indicators from the training part of the fold. A program code is a name in numerical form, so subtracting two codes would be misleading. We also excluded six fields whose availability at enrollment was uncertain.

Logistic regression gives each class a linear score. KNN asks nearby students to vote. The support vector machine seeks a wide margin, and its radial kernel allows a curved boundary. With all features, SVM reached 0.718 macro-F1. Logistic regression came close. Let us see whether the same model leads before grades exist.

Покажите results/cv.csv. Приведите пример пересчёта возраста в стандартные отклонения. Передайте слово Алишеру.

## Alisher, slides 7–10, 4–7 min

**7–8.** A decision tree asks questions that make the resulting groups more homogeneous. An unrestricted tree can learn details that fail to repeat. We limited depth and leaf size. Our enrollment forest averages 80 trees. Each tree draws students with replacement and considers random subsets of features. That diversity helps when individual trees make different mistakes.

Boosting takes a different route. Each new tree makes a small correction to the scores built so far. On slide eight, read across the Forest row. Macro-F1 goes from 0.518 to 0.711. Now look down the last column. Boosting finds more dropouts on average, while SVM narrowly leads on our primary measure.

Покажите две строки таблицы. Объясните, почему разброс между фолдами не равен доказательству значимости. В запасе держите пример Gini из руководства.

**9–10.** We chose the winners before opening validation results. On the same 708 students, the forest at enrollment scored 0.533. The full SVM scored 0.719. The difference includes two semesters of records and a change of algorithm. Waiting that long would cost us the first opportunity to help.

Read the top row of the matrix. The SVM caught 171 dropouts, assigned 36 to Enrolled and 20 to Graduate. Shuffling second-semester passes caused the largest performance loss. Even so, nine of the fifteen mistakes with the highest graduate probabilities were actual dropouts. One student passed six subjects and still left. We cannot infer the reason from this record.

Проведите пальцем по первой строке matrix_S.png. В errors.csv покажите 1041. Уточните, что калибровка нужна для вероятностей SVM.

## Symbat, slides 11–12, 7–9 min

**11.** Could we find different advising needs without telling the algorithm who left? We used five fields covering age, payment status and academic progress. We scaled numeric values and encoded payment status. K-means assigns each point to its closest center and updates the centers until assignments settle.

We tried two through seven groups. Inertia kept decreasing. The silhouette score, which compares cohesion with separation, peaked at five. Two groups came close, so five is a useful interpretation rather than a uniquely correct answer. Follow a point from the left map to the right. It stays in place. Only its color changes. The two principal components retain about eighty percent of the variation.

Откройте selection.png при вопросе про локоть. Объясните, что на projection.png исходы добавлены после обучения.

**12.** Compare the two groups with zero median passes. One typically registered for six units. Its dropout rate was 94.3 percent. The other had zero median registrations and a rate of 48.4 percent. For the first group, I would check attendance and access to tutoring. For the second, I would first verify the administrative record. We might also offer flexible meetings to older entrants. These profiles require later information, so they cannot determine our first invitations.

Назовите размеры групп 422 и 122 из profiles.csv. Не приписывайте студентам работу или мотивы.

## Statistics lead or Symbat, slide 13, 9–10 min

The SVM lead over boosting was about one thousandth of macro-F1. We compared matched folds and obtained a paired p-value of 0.900. Training overlap limits that test. For three comparisons our cutoff was about 0.0167. Both financial comparisons passed it. Late payment coincided with 62.1 percentage points higher dropout. Scholarship recipients had 25.8 points lower dropout. Recipients were younger on average, so we cannot attribute the gap to financial aid alone.

Покажите results/tests.csv. Объясните знаки эффектов и разные хвосты распределения.

## Alisher, slides 14–15, 10–12 min

**14.** Return to the first month. We sort only the enrollment forest scores, from highest to lowest. The red line marks the last available appointment on this validation sample. It is about 0.45. On another cohort it will move. Among 150 invitations we reached 102 students who later dropped out. Dividing by 150 gives 68 percent precision. Dividing by all 227 dropouts gives 44.9 percent recall. Random invitations would reach about 48 on average.

**15.** We still missed 125 students, so we should keep self-referral open. Start each private meeting by asking what would help. Offer aid referrals or academic planning, and check whether the process reaches different groups fairly. We need a new cohort to check score reliability and a pilot to measure whether meetings improve retention. Our results describe local validation. The official benchmark requires the instructor’s files.

На risk.png покажите правый хвост. Завершите разницей между попаданием в список и реально предотвращённым уходом. Оставьте время для перехода к вопросам.
