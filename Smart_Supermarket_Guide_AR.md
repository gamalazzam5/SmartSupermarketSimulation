<div dir="rtl">

<div class="cover">

# Smart Supermarket Simulation

## دليل المذاكرة من الصفر

بالعامية المصرية، مبني على الملفات الفعلية للمشروع

AnyLogic 8.9.10 Personal Learning Edition

</div>

## الفهرس

| الجزء | العنوان |
|---|---|
| [Part 1](#part1) | [مقدمة في الـ Simulation](#part1) |
| [Part 2](#part2) | [فهم AnyLogic](#part2) |
| [Part 3](#part3) | [فهم السوبر ماركت بتاعنا](#part3) |
| [Part 4](#part4) | [الـ Process Modeling Library بلوك بلوك](#part4) |
| [Part 5](#part5) | [الـ Agents والـ Java](#part5) |
| [Part 6](#part6) | [شرح الـ Dashboard](#part6) |
| [Part 7](#part7) | [تجارب المحاكاة (Experiments)](#part7) |
| [Part 8](#part8) | [تحليل السيناريوهات](#part8) |
| [Part 9](#part9) | [فهم الـ Java بالتفصيل](#part9) |
| [Part 10](#part10) | [إزاي تقدم المشروع](#part10) |
| [Part 11](#part11) | [أسئلة الدكتور وإجاباتها](#part11) |
| [Part 12](#part12) | [القاموس (Glossary)](#part12) |

---

## إزاي تذاكر الكتاب ده

الكتاب مكتوب لواحد **ما يعرفش أي حاجة** عن الموضوع. امشي بالترتيب:

| الخطوة | اقرأ | الهدف |
|---|---|---|
| 1 | Part 1 و 2 | تفهم يعني إيه Simulation و AnyLogic |
| 2 | Part 3 و 4 | تفهم السوبر ماركت بتاعنا ماشي إزاي |
| 3 | Part 5 و 9 | تفهم الـ Java |
| 4 | Part 6 و 7 و 8 | تفهم الـ Dashboard والتجارب والنتائج |
| 5 | Part 10 و 11 | تحضّر للمناقشة |
| طول الوقت | Part 12 | القاموس: أي كلمة غريبة دوّر عليها فيه |

**علامات هتقابلها:**

- **[في المشروع]** = حاجة موجودة فعلا في ملفاتك.
- **[نظري]** = معلومة عامة للفهم، مش متنفذة في المشروع.
- **[افتراض]** = رقم أو قاعدة إحنا اخترناها، مش متقاسة من سوبر ماركت حقيقي.

أحسن طريقة للمذاكرة: افتح المشروع على AnyLogic جنبك، وكل ما تقرأ حاجة شوفها بعينك.

---

<a id="part1"></a>

# Part 1 — مقدمة في الـ Simulation

## 1.1 يعني إيه Simulation Modeling؟

**Simulation** يعني "محاكاة": نعمل نسخة على الكمبيوتر من حاجة بتحصل في الحقيقة، ونخليها "تعيش" قدامنا ونقيس اللي بيحصل فيها.

**Model** (النموذج) هو النسخة المبسطة دي. مبسطة لأننا بناخد من الحقيقة **الحاجات المهمة للسؤال بتاعنا بس**.

**مثال:** سؤالنا "الزبون بيستنى قد إيه عند الكاشير؟"

| مهم للسؤال (حطيناه) | مش مهم للسؤال (سيبناه) |
|---|---|
| الزباين بييجوا كل قد إيه | لون هدوم الزبون الحقيقي |
| بيتسوقوا وقت قد إيه | سعر كل منتج |
| الكاشير بياخد وقت قد إيه | درجة حرارة المحل |
| فيه كام كاشير | اسم الكاشير |

يعني **Simulation Modeling** = بناء الـ model + تشغيله + قراءة النتائج + أخذ قرار.

## 1.2 ليه الشركات بتستخدم Simulation؟

1. **أرخص من التجربة الحقيقية.** عايز تعرف لو زودت 2 كاشير هيحصل إيه؟ مش لازم تعيّن ناس وتشتري ماكينات عشان تجرب.
2. **أسرع.** يوم كامل (12 ساعة) بيتحاكى في ثواني.
3. **آمن.** تقدر تجرب أسوأ حالة (زحمة جامدة) من غير ما زبون حقيقي يزعل.
4. **عادل في المقارنة.** تقدر تدي نفس الزباين بالظبط لـ 3 كاشير ومرة تانية لـ 5 كاشير. ده مستحيل في الحقيقة.
5. **بيتعامل مع العشوائية.** الزباين مش بييجوا بمواعيد منتظمة، والحساب على الورق بيبقى صعب.

## 1.3 يعني إيه AnyLogic؟

**AnyLogic** برنامج لبناء وتشغيل الـ simulation models. بيدعم 3 طرق:

| الطريقة | الفكرة ببساطة | عندنا؟ |
|---|---|---|
| **Discrete Event** | حاجات بتمشي في خطوات: توصل، تستنى، تتخدم، تمشي | **[في المشروع]** دي الأساس |
| **Agent-Based** | كل عنصر "كائن" له صفات وسلوك | **[في المشروع]** كل زبون Agent |
| **System Dynamics** | كميات وتدفقات (خزانات ومعدلات) | **[نظري]** مش مستخدمة |

النسخة اللي على جهازك: **AnyLogic 8.9.10 Personal Learning Edition (PLE)**، نسخة مجانية للتعلم وليها حدود على حجم الـ model.

## 1.4 المشروع بتاعنا بيحل إيه؟

**المشكلة:** صاحب السوبر ماركت محتار:

- لو الكاشيرات **قليلين** → طابور طويل وزباين زعلانة.
- لو الكاشيرات **كتير** → بيدفع مرتبات لناس قاعدة فاضية.

**السؤال:** محتاجين كام كاشير حسب كمية الزباين؟

**الـ model بيقيس:** وقت الانتظار، طول الطابور، نسبة انشغال الكاشير، الوقت الكلي في المحل، وعدد الزباين اللي خلصوا.

## 1.5 النظام الحقيقي vs النظام المحاكى

| في الحقيقة | في الـ Simulation بتاعنا |
|---|---|
| باب المحل | بلوك `source` بيخلق زباين |
| زبون | Agent من نوع `Customer` |
| بيلف في الأقسام | بلوك `shopping` (تأخير زمني) + حركة animation |
| الطابور | طابور بلوك `checkoutQueue` |
| الكاشيرات | `cashiers` (مجموعة Resources) |
| الحساب | بلوك `checkoutService` (تأخير زمني) |
| باب الخروج | بلوك `exit` |
| ساعة الحيطة | **Model time** (بالدقايق) |
| الصدفة (مين ييجي إمتى) | أرقام عشوائية بـ **seed** |

> مهم جدا: نتائج الـ model صح **بالنسبة للافتراضات اللي حطيناها**. هي مش حقائق عن سوبر ماركت حقيقي، لأننا ما قسناش بيانات من محل فعلي.

---

<a id="part2"></a>

# Part 2 — فهم AnyLogic

## 2.1 الواجهة (Interface)

لما تفتح AnyLogic بتشوف:

| المنطقة | مكانها | بتعمل إيه |
|---|---|---|
| **Toolbar** | فوق | أزرار Save و Build وزرار Run الأخضر |
| **Projects view** | شمال | شجرة المشروع: الـ Agents والـ experiments |
| **Graphical editor** | في النص | الرسم: البلوكات والأشكال |
| **Properties** | يمين | إعدادات أي حاجة تختارها |
| **Palette** | شمال | العناصر اللي بتسحبها (blocks, shapes, charts) |
| **Console** | تحت | رسائل وأخطاء |

لو منطقة مش ظاهرة: من منيو **View** افتحها.

## 2.2 المشروع والـ Model

- ملف المشروع عندنا: `SmartSupermarketSimulation.alp`. امتداد **`.alp`** يعني AnyLogic Project، وهو من جوه ملف نصي (XML).
- **Model** هو كل اللي جوه الملف: الـ Agents والـ Java والـ experiments.

**تفتحه إزاي:** File ← Open ← اختار الملف.

> **تحذير مهم:** الملف ده **متولّد بسكريبت** اسمه `tools/generate_model.py`. لو عدلت جوه AnyLogic وبعدين شغلت السكريبت، تعديلاتك هتتمسح. ولو عايز تجرب حاجة، اعمل **File ← Save As** نسخة في فولدر تاني.

## 2.3 يعني إيه Agent؟

**Agent** = "كائن" له **بيانات** (صفات) و**سلوك** (حاجات بيعملها).

مثال من السوبر ماركت: الزبون رقم 17

- بياناته: وصل الساعة 00:34، معاه 9 حاجات، لونه أزرق لأنه دخل قسم الألبان الأول.
- سلوكه: يتسوق، يقف في الطابور، يحاسب، يمشي.

`Customer` هو **النوع** (القالب)، وكل زبون في المحل **نسخة** منه. زي "إنسان" نوع، وأحمد ومنى نسخ.

## 2.4 الـ Main Agent

**`Main`** هو الـ Agent الكبير اللي جواه كل حاجة: المحل نفسه. فيه:

- الـ flowchart (البلوكات)
- الكاشيرات
- مجموعة الزباين `customers`
- الـ parameters والمتغيرات والـ functions
- رسمة المحل والـ Dashboard

المشروع فيه نوعين Agents بس: **`Main`** و **`Customer`**.

## 2.5 الـ Presentation

**Presentation** = كل حاجة بتتشاف وقت التشغيل: مستطيلات، دواير، نصوص، charts، أزرار، sliders.

مثال: الكاشير C1 مستطيل لونه بيتغير: أخضر (فاضي)، أحمر (مشغول)، رمادي (مقفول).

عندنا 3 شاشات (**View Areas**):

| الشاشة | فيها |
|---|---|
| **Store view** | رسمة المحل المتحركة + التحكم |
| **Dashboard** | الأرقام والرسوم البيانية |
| **Process logic** | الـ flowchart والمتغيرات |

## 2.6 الـ Properties panel

أي حاجة تدوس عليها، إعداداتها بتظهر في **Properties**.

**جرب:** افتح `Main`، دوس على بلوك `shopping`. هتلاقي **Delay time** مكتوب فيه:

<div dir="ltr">

```text
((Customer) agent).shoppingTime
```

</div>

معناها: "مدة التأخير = وقت التسوق بتاع الزبون ده بالذات".

## 2.7 الـ Process Modeling Library (PML)

مكتبة بلوكات جاهزة لوصف **خطوات** بيمشي فيها العملاء: Source, Delay, Seize, Release, Sink وغيرهم. بتوصلهم ببعض زي مواسير، والزبون بيمشي فيها.

## 2.8 الـ Experiments

**Experiment** = "طريقة تشغيل" للـ model: بأي parameters، ولحد إمتى، وكام مرة.

| Experiment | المثال |
|---|---|
| `Simulation` | شغّل يوم واحد وأنا بتفرج |
| `ScenarioComparison` | شغّل 60 يوم وقارن |
| `ValidationTests` | اتأكد إن الـ model مش بيغلط |

## 2.9 Simulation time vs Real time

- **Model time (وقت المحاكاة):** الوقت جوه المحل. وحدته عندنا **الدقيقة**. اليوم = 720 دقيقة = 12 ساعة.
- **Real time:** وقتك إنت وإنت قاعد قدام الشاشة.

الـ slider اللي اسمه **Speed** بيحدد: كام دقيقة محاكاة في كل ثانية حقيقية.

<div dir="ltr">

```text
Speed = 4   ->  720 / 4  = 180 real seconds (3 minutes)
Speed = 60  ->  720 / 60 =  12 real seconds
```

</div>

وفيه كمان **virtual time mode** (أسرع حاجة ممكنة، من غير انتظار)، ودي اللي التجارب الكبيرة بتشتغل بيها.

> السرعة **ما بتغيرش النتائج**. بتغير بس سرعة الفرجة.

---

<a id="part3"></a>

# Part 3 — فهم السوبر ماركت بتاعنا

## 3.1 الـ flowchart الكامل

```mermaid
flowchart TD
    A["source : Source<br/>الزبون يدخل"] --> B["shopping : Delay<br/>يتسوق"]
    B --> C{"checkoutQueue : Seize<br/>فيه كاشير فاضي؟"}
    C -- "لأ: يستنى" --> C
    C -- "أيوه: ياخده" --> D["checkoutService : Delay<br/>الحساب"]
    D --> E["releaseCashier : Release<br/>يسيب الكاشير"]
    E --> F["leaving : Delay 0.5 دقيقة<br/>يمشي للباب"]
    F --> G["exit : Sink<br/>خرج"]
    P[("cashiers : ResourcePool")] -.-> C
    E -.-> P
```

![Process logic](screenshots/04_process_logic.png)

## 3.2 الزبون بيتخلق إزاي؟

بلوك `source` بيسأل: "الزبون الجاي بعد قد إيه؟" والإجابة من السطر ده:

<div dir="ltr">

```text
demand().nextInterarrival(arrivalRatePerHour)
```

</div>

- `arrivalRatePerHour = 30` يعني في المتوسط 30 زبون في الساعة = واحد كل دقيقتين.
- لكن **مش** كل دقيقتين بالظبط: أحيانا بعد 10 ثواني، وأحيانا بعد 6 دقايق. التوزيع ده اسمه **Exponential**، وبيعمل وصول من نوع **Poisson process**. **[افتراض]**

بعدها `source` يعمل `new Customer()` ويحطه في مجموعة `customers`، وينادي `customerArrives` اللي بتدي الزبون صفاته.

## 3.3 صفات الزبون (Customer properties)

| المتغير | معناه | مثال |
|---|---|---|
| `customerId` | رقم الزبون | 17 |
| `arrivalTime` | وصل إمتى (دقيقة) | 34.2 |
| `numberOfItems` | معاه كام حاجة | 9 |
| `route` | الأقسام اللي هيلف عليها | {1, 3} |
| `shoppingCategory` | أول قسم | Dairy Products |
| `shoppingTime` | هيتسوق قد إيه | 11.4 |
| `checkoutFactor` | هو بطيء ولا سريع في الحساب | 1.08 |
| `queueEntryTime` | دخل الطابور إمتى | 45.6 |
| `waitingTime` | استنى قد إيه | 1.3 |
| `station` | رقم الكاشير (0 = C1) | 2 |
| `checkoutTime` | الحساب خد قد إيه | 3.4 |
| `totalTimeInStore` | الوقت الكلي | 16.6 |
| `state` | هو فين دلوقتي | "Waiting" |
| `currentLeg` | بيتفرج على أنهي قسم في رحلته (للحركة) | 1 |
| `color` | لونه على الشاشة | أزرق |

الأرقام في عمود "مثال" للتوضيح بس.

## 3.4 دورة حياة الزبون (Lifecycle)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Created
    Created --> Shopping
    Shopping --> Waiting
    Waiting --> Checkout
    Checkout --> Leaving
    Leaving --> Exited
    Exited --> [*]
```

| الـ state | بيتغير في الـ function |
|---|---|
| Created | القيمة الابتدائية |
| Shopping | `customerArrives` |
| Waiting | `joinQueue` |
| Checkout | `startCheckout` |
| Leaving | `walkOut` |
| Exited | `customerLeaves` |

## 3.5 المدخل (Entrance)

مربع أخضر مكتوب عليه ENTRANCE وتحته عدد اللي دخلوا. الزبون الجديد بيظهر عنده (`c.jumpTo(80, 650)`).

## 3.6 أقسام التسوق

| رقم | القسم | لون الزبون |
|---|---|---|
| 0 | Fruits & Vegetables | أخضر |
| 1 | Dairy Products | أزرق |
| 2 | Bakery | بني |
| 3 | Beverages | تركواز |
| 4 | Snacks & Groceries | بنفسجي |

كل زبون بيختار **1 أو 2 أو 3 أقسام** (باحتمال متساوي)، وبيزورهم بترتيب أرقامهم. **[افتراض]**

عشان كده هتلاحظ زباين خضرا كتير: لو الزبون اختار قسم 0 مع أي حاجة، قسم 0 هو الأول.

**مهم:** الأقسام بتأثر على **الرسم بس**. وقت التسوق وعدد الحاجات مش بيعتمدوا على القسم.

## 3.7 الـ Checkout

لما الزبون يخلص تسوق يروح للحساب. مدة الحساب: **[افتراض]**

<div dir="ltr">

```text
checkoutTime = avgCheckoutMinutes x checkoutFactor x (0.5 + 0.5 x items / avgItems) x STATION_FACTOR
```

</div>

**مثال:** زبون معاه 12 حاجة، `checkoutFactor = 1.2`، راح للكاشير C3 (معامله 1.10):

<div dir="ltr">

```text
3 x 1.2 x (0.5 + 0.5 x 12/8) x 1.10
= 3 x 1.2 x 1.25 x 1.10
= 4.95 minutes
```

</div>

نص الوقت ثابت (سلام ودفع)، والنص التاني بيكبر مع عدد الحاجات.

## 3.8 الطابور (Queue)

- طابور **واحد مشترك** لكل الكاشيرات.
- القاعدة **FIFO** (First In First Out): اللي ييجي الأول يتخدم الأول.
- ملوش حد أقصى، ومحدش بيزهق ويمشي. **[افتراض]**

![زحمة في الطابور](screenshots/07_congested_queue.png)

## 3.9 الكاشيرات

- 8 أماكن (C1 لحد C8)، والمفتوح منهم في الأول **3**.
- لكل كاشير سرعة مختلفة (الرقم الأكبر = أبطأ):

| C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
|---|---|---|---|---|---|---|---|
| 0.90 | 1.00 | 1.10 | 0.95 | 1.05 | 1.00 | 0.92 | 1.08 |

- الزبون بياخد **أقل رقم كاشير فاضي**. عشان كده C1 دايما أكتر واحد مشغول.
- لو قفلت كاشير وهو بيحاسب زبون، **بيخلصه الأول**.

## 3.10 الخروج (Exit)

الزبون بيمشي نص دقيقة لباب الخروج، وبعدين `exit` بيسجل وقته الكلي ويمسحه من الـ model.

## 3.11 مثال كامل: رحلة زبون واحد

الأرقام دي توضيحية:

| الوقت (دقيقة) | اللي حصل | اللي اتسجل |
|---|---|---|
| 20.0 | دخل | `entered` زاد 1 |
| 20.0 | بدأ يتسوق 10 دقايق | `state = "Shopping"` |
| 30.0 | دخل الطابور | `queueLength` زاد 1 |
| 32.5 | كاشير C2 فضي | `waitingTime = 2.5` |
| 35.5 | خلص الحساب (3 دقايق) | `checkoutDone` زاد 1 |
| 36.0 | وصل الباب | `totalTimeInStore = 16.0` |

<div dir="ltr">

```text
Waiting time  = 32.5 - 30.0 = 2.5
Time in store = 36.0 - 20.0 = 16.0
              = 10 shopping + 2.5 waiting + 3 checkout + 0.5 walking
```

</div>

---

<a id="part4"></a>

# Part 4 — الـ Process Modeling Library بلوك بلوك

**فكرة عامة:** البلوكات محطات، والزبون (الـ agent) بيعدي عليها. كل بلوك ليه **ports** (مداخل ومخارج)، وفيه أماكن تكتب فيها Java بتتنفذ في لحظة معينة:

| المكان | بيتنفذ إمتى |
|---|---|
| `onEnter` | لما الزبون يدخل البلوك |
| `onExit` | لما يخرج منه |
| `onSeizeUnit` | لما ياخد resource (في `Seize` بس) |

## 4.1 Source

**1. بيعمل إيه؟** بيخلق agents جديدة ويدخلها في الـ flowchart.

**2. ليه بنستخدمه؟** من غيره مفيش زباين.

**3. في مشروعنا [في المشروع]:** اسمه `source`.

| الإعداد | القيمة | المعنى |
|---|---|---|
| Arrivals defined by | Interarrival time | بنحدد الزمن بين زبون والتاني |
| Interarrival time | `demand().nextInterarrival(arrivalRatePerHour)` دقيقة | رقم عشوائي كل مرة |
| New agent | `new Customer()` | نوع الزبون |
| Population | `customers` | بيتحط في المجموعة دي |
| On exit | `customerArrives((Customer) agent);` | إدي الزبون صفاته |

**4. مثال:** المعدل 30/ساعة، والرقم العشوائي طلع 0.5:

<div dir="ltr">

```text
interarrival = -ln(1 - 0.5) x 60 / 30 = 0.693 x 2 = 1.39 minutes
```

</div>

**5. لو شلناه أو غيرناه؟**

- شلناه: مفيش زباين، وكل الأرقام صفر.
- كبّرنا المعدل لـ 75: الطابور بيكبر طول اليوم (سيناريو S4).
- خلناه كل دقيقتين بالظبط **[نظري]**: العشوائية تقل والطابور يبقى أقصر من الواقع.

## 4.2 Queue

**1. بيعمل إيه؟** مكان انتظار: الـ agents بتقف فيه بالترتيب لحد ما البلوك اللي بعده يقبلها.

**2. ليه بنستخدمه؟** عشان نمثل الطوابير.

**3. في مشروعنا — خلي بالك:**

> **مشروعنا مفيهوش بلوك `Queue` منفصل.** بلوك `Seize` جواه طابور داخلي، وسميناه `checkoutQueue` لأنه هو اللي بيمثل الطابور.

ليه؟ لأن `Seize` لوحده بيعمل الاتنين: "استنى" + "خد كاشير". لو حطينا `Queue` قبله هيبقى تكرار.

وفيه كمان متغير اسمه `waiting` (قايمة Java) بنستخدمه **للرسم بس**: يرتب الزباين في خط متعرج على الشاشة.

**4. مثال:** 3 كاشيرات مشغولين، وزبون رابع وصل: يقعد في طابور `checkoutQueue` ويتعد في `queueLength`.

**5. لو غيرناه؟** **[نظري]** لو استخدمنا `Queue` بسعة محدودة (مثلا 10)، لازم نقرر إيه اللي يحصل للزبون رقم 11. عندنا الطابور مفتوح (Maximum capacity).

**لو الدكتور سأل "فين الـ Queue؟"**: *"The queue is the built-in queue of the Seize block, named checkoutQueue."*

## 4.3 ResourcePool (مش في قايمتك بس لازم تفهمه)

**`cashiers`** = مجموعة وحدات (Resources) بتتحجز وترجع. نوعها **Static** وعددها `numCashiers`.

هو بيعرف **كام** كاشير فاضي، لكن مش بيهمه "أنهي واحد". رقم الكاشير (C1, C2...) إحنا بنحسبه في `StoreStats` عشان الرسم والإحصائيات.

## 4.4 Seize

**1. بيعمل إيه؟** الزبون يطلب resource. لو فاضي ياخده ويعدي، لو لأ يستنى.

**2. ليه؟** عشان عدد الكاشيرات محدود. دي النقطة اللي بتعمل الزحمة.

**3. في مشروعنا:** اسمه `checkoutQueue`.

| الإعداد | القيمة |
|---|---|
| Resource pool | `cashiers` |
| Queue capacity | Maximum |
| On enter | `joinQueue((Customer) agent);` |
| On seize unit | `startCheckout((Customer) agent);` |

الفرق بين الاتنين هو **وقت الانتظار**:

```mermaid
sequenceDiagram
    participant C as Customer
    participant S as checkoutQueue
    participant P as cashiers
    C->>S: onEnter : joinQueue (queueEntryTime)
    S->>P: عايز كاشير
    P-->>S: اتفضل (لما واحد يفضى)
    S->>C: onSeizeUnit : startCheckout (waitingTime)
```

**4. مثال:** دخل الدقيقة 30، وخد كاشير الدقيقة 32.5 → انتظر 2.5. لو فيه كاشير فاضي فورا → انتظر 0.

**5. لو شلناه؟** الزباين هتروح للحساب من غير ما تحجز كاشير: كأن فيه كاشيرات بلا نهاية، ومفيش طابور خالص، والمشروع كله يفقد معناه.

## 4.5 Delay

**1. بيعمل إيه؟** يمسك الـ agent مدة زمنية وبعدين يسيبه.

**2. ليه؟** أي نشاط بياخد وقت.

**3. في مشروعنا:** مستخدم **3 مرات**:

| الاسم | المدة | بيمثل | Java |
|---|---|---|---|
| `shopping` | `shoppingTime` | التسوق | onEnter: `walkToShelf` |
| `checkoutService` | `checkoutTime` | الحساب | لا يوجد |
| `leaving` | `0.5` دقيقة | المشي للباب | onEnter: `walkOut` |

التلاتة سعتهم **Maximum**: أي عدد زباين يقدر يتسوق في نفس الوقت.

**4. مثال:** زبون `shoppingTime = 11.4` دخل الدقيقة 34.2 → يخرج من `shopping` الدقيقة 45.6.

**5. لو غيرناه؟**

- زودنا متوسط التسوق من 12 لـ 30: الزباين جوه المحل في نفس الوقت يزيدوا.
- زودنا متوسط الحساب من 3 لـ 7: الكاشيرات تنشغل أكتر والطابور يكبر. (جربناها بالـ slider: الانشغال وصل حوالي 92% وفيه حوالي 50 في الطابور.)

## 4.6 Release

**1. بيعمل إيه؟** يرجّع الـ resource للـ pool.

**2. ليه؟** عشان الكاشير يخدم الزبون اللي بعده.

**3. في مشروعنا:** `releaseCashier`، وفيه onEnter: `finishCheckout((Customer) agent);` اللي بيعلّم الكاشير "فاضي" ويزود `checkoutDone`.

**4. مثال:** C2 خلص الدقيقة 35.5 → يرجع للـ pool → أول واحد في الطابور ياخده فورا.

**5. لو شلناه؟** **[نظري — ما جربناهوش]** أول 3 زباين هياخدوا الكاشيرات ومش هيرجعوهم، والطابور هيقف للأبد، وغالبا AnyLogic هيطلع error لما الزبون يوصل للنهاية وهو لسه ماسك resource.

**Seize vs Release:** Seize = "احجز"، Release = "سيب". لازم كل Seize يقابله Release.

## 4.7 Sink

**1. بيعمل إيه؟** آخر محطة: الـ agent بيخرج من الـ model.

**2. ليه؟** عشان الزباين ما تتراكمش في الذاكرة، وعشان نعرف مين خلص.

**3. في مشروعنا:** `exit`، وفيه onEnter: `customerLeaves((Customer) agent);` اللي بيحسب `totalTimeInStore`.

**4. مثال:** وصل الدقيقة 20 وخرج 36 → وقته 16 دقيقة.

**5. لو شلناه؟** **[نظري]** آخر بلوك هيبقى مخرجه مش موصل، والـ model مش هيشتغل صح، ومش هنعرف نحسب الوقت الكلي.

---

<a id="part5"></a>

# Part 5 — الـ Agents والـ Java

## 5.1 أساسيات Java في دقيقتين

| المفهوم | معناه | مثال |
|---|---|---|
| **Variable** | علبة فيها قيمة | `int entered = 0;` |
| **Type** | نوع القيمة | `int` صحيح، `double` كسري، `boolean` صح/غلط، `String` نص |
| **Method / Function** | مجموعة أوامر ليها اسم | `finishCheckout(c)` |
| **Parameter (للـ method)** | قيمة بتدخلها | `c` |
| **Return** | القيمة اللي بترجعها | `return station;` |
| `void` | الـ method ما بترجعش حاجة | |
| **Class** | قالب كائن | `Customer` |
| **Object** | نسخة من الـ class | الزبون رقم 17 |
| **Array** | صف قيم مترقم من 0 | `busy[0]` |
| `;` | نهاية الأمر | |
| `.` | "بتاع" | `c.waitingTime` = وقت انتظار c |
| `++` | زود 1 | `entered++` |
| `+=` | زود عليه | `waitSum += waited` |
| `if` | لو | |
| `for` | كرر | |

## 5.2 فين الـ Java في مشروعنا؟

| المكان | فيه إيه |
|---|---|
| جوه `Main` | functions بتربط البلوكات بالإحصائيات والرسم |
| جوه `Customer` | متغيرات بس |
| `StoreStats` | **كل** حسابات الـ KPIs |
| `DemandGenerator` | كل الأرقام العشوائية |
| `Scenario` | تعريف السيناريوهات |
| الـ experiments | تسجيل النتائج وكتابة ملفات CSV |

ملفات `StoreStats` و `DemandGenerator` و `Scenario` موجودة في فولدر `src/` ونسخة منها جوه الـ `.alp`.

**ليه فصلناهم؟** ده **Separation of Concerns**: الحسابات لوحدها والرسم لوحده، فنقدر نختبر الحسابات من غير ما نفتح AnyLogic (29 اختبار في `tests/`).

## 5.3 الـ Parameters والـ Variables

**Parameter** = إعداد بتحدده **من بره** قبل أو أثناء التشغيل. **Variable** = حاجة الـ model بيغيرها وهو شغال.

**Parameters في `Main`:**

| الاسم | النوع | القيمة | المعنى |
|---|---|---|---|
| `numCashiers` | int | 3 | عدد الكاشيرات |
| `arrivalRatePerHour` | double | 30 | زباين في الساعة |
| `avgShoppingMinutes` | double | 12 | متوسط التسوق |
| `avgCheckoutMinutes` | double | 3 | متوسط الحساب |
| `avgItems` | double | 8 | متوسط عدد الحاجات |
| `randomSeed` | long | 42 | بذرة العشوائية |

**Variables مهمة في `Main`:**

| الاسم | بيخزن |
|---|---|
| `storeStats` | كائن الإحصائيات |
| `demandGenerator` | كائن العشوائية |
| `waiting` | قايمة المنتظرين (للرسم) |
| `recentArrivals` | أوقات وصول آخر 60 دقيقة |
| `lastCustomerId` | آخر رقم زبون |
| `nextSampleTime` | إمتى ناخد القراءة الجاية |
| `consistencyChecks` / `consistencyErrors` | عدد الفحوصات / الأخطاء |
| `speed` | سرعة العرض |
| `dsArrivals`, `dsQueue`, `dsWait`, `dsEntered`, `dsServed` | **DataSets** للرسوم البيانية |

**ثوابت (constants):**

<div dir="ltr">

```java
public static final int MAX_STATIONS = 8;
/** Relative speed of each cashier (1.0 = average); larger is slower. */
public static final double[] STATION_FACTOR = {0.90, 1.00, 1.10, 0.95, 1.05, 1.00, 0.92, 1.08};
public static final String[] SECTION_NAMES = {"Fruits & Vegetables", "Dairy Products", "Bakery", "Beverages", "Snacks & Groceries"};
private static final int[] SECTION_COLORS = {0x2E7D32, 0x1565C0, 0xA15C14, 0x00838F, 0x8E24AA};
```

</div>

`static final` يعني قيمة ثابتة ما بتتغيرش.

## 5.4 الـ Functions في `Main` سطر بسطر

### `stats()` و `demand()`

<div dir="ltr">

```java
StoreStats stats() {
    if (storeStats == null)
        storeStats = new StoreStats(MAX_STATIONS, numCashiers);
    return storeStats;
}
```

</div>

| السطر | الشرح |
|---|---|
| `if (storeStats == null)` | لو الكائن لسه ما اتعملش |
| `storeStats = new StoreStats(...)` | اعمله: 8 أماكن و `numCashiers` مفتوحين |
| `return storeStats;` | رجّعه |

`demand()` نفس الفكرة بالظبط لكائن العشوائية:

<div dir="ltr">

```java
DemandGenerator demand() {
    if (demandGenerator == null)
        demandGenerator = new DemandGenerator(randomSeed);
    return demandGenerator;
}
```

</div>

الأسلوب ده اسمه **lazy initialization**: اعمل الحاجة أول ما تحتاجها.

### `customerArrives`

<div dir="ltr">

```java
void customerArrives(Customer c) {
    c.customerId = ++lastCustomerId;
    c.arrivalTime = time();
    c.numberOfItems = demand().nextItems(avgItems);
    c.route = demand().nextSections(SECTION_NAMES.length);
    c.shoppingCategory = SECTION_NAMES[c.route[0]];
    c.shoppingTime = demand().nextShoppingTime(avgShoppingMinutes);
    c.checkoutFactor = demand().nextCheckoutFactor();
    c.color = new Color(SECTION_COLORS[c.route[0]]);
    c.state = "Shopping";
    c.jumpTo(80, 650);
    stats().customerEntered(time());
    recentArrivals.add(time());
}
```

</div>

| السطر | الشرح |
|---|---|
| `c.customerId = ++lastCustomerId;` | زود العداد واديه للزبون |
| `c.arrivalTime = time();` | `time()` = الوقت الحالي في المحاكاة |
| `c.numberOfItems = ...` | عدد حاجاته (عشوائي) |
| `c.route = ...` | الأقسام اللي هيزورها |
| `c.shoppingCategory = ...` | اسم أول قسم |
| `c.shoppingTime = ...` | مدة تسوقه |
| `c.checkoutFactor = ...` | سرعته في الحساب |
| `c.color = ...` | لونه حسب أول قسم |
| `c.state = "Shopping";` | حالته |
| `c.jumpTo(80, 650);` | حطه فورا عند المدخل |
| `stats().customerEntered(time());` | سجل إنه دخل |
| `recentArrivals.add(time());` | سجل وقت وصوله للرسم البياني |

**ملحوظة ذكية:** كل صفاته العشوائية بتتحدد **لحظة دخوله**. ليه؟ عشان الزبون رقم 17 يفضل نفس الشخص سواء فيه 3 كاشيرات أو 5.

### `walkToShelf` (حركة بس)

<div dir="ltr">

```java
void walkToShelf(Customer c) {
    double legTime = c.shoppingTime / c.route.length;
    int leg = Math.min((int) ((time() - c.arrivalTime) / legTime), c.route.length - 1);
    if (leg == c.currentLeg)
        return;
    c.currentLeg = leg;
    // aisle position inside the section; spread by customer number so people do not overlap
    double x = 30 + c.route[leg] * 228 + 62 + (c.customerId % 2) * 76 + (c.customerId % 5) * 3 - 6;
    double y = 195 + (c.customerId * 37 + leg * 71) % 210;
    c.moveToInTime(x, y, Math.max(0.01, Math.min(1.5, 0.5 * legTime)));
}
```

</div>

| السطر | الشرح |
|---|---|
| `legTime = shoppingTime / route.length` | قسم وقت التسوق على عدد الأقسام |
| `leg = ...` | هو المفروض في أنهي قسم دلوقتي |
| `if (leg == c.currentLeg) return;` | لو لسه في نفس القسم ما تعملش حاجة |
| `x = ...`, `y = ...` | مكان وسط الرفوف، بيختلف حسب رقمه عشان ما يركبوش فوق بعض |
| `c.moveToInTime(x, y, ...)` | امشي للمكان ده في المدة دي |

**مثال:** تسوقه 12 دقيقة و 3 أقسام → كل قسم 4 دقايق. بعد 9 دقايق من وصوله: `9 / 4 = 2.25` → leg = 2 (القسم التالت).

### `joinQueue`

<div dir="ltr">

```java
void joinQueue(Customer c) {
    c.state = "Waiting";
    c.queueEntryTime = time();
    stats().joinedQueue(time(), time() - c.arrivalTime);
    waiting.add(c);
    arrangeQueue();
}
```

</div>

| السطر | الشرح |
|---|---|
| `c.state = "Waiting";` | حالته |
| `c.queueEntryTime = time();` | **مهم:** بداية الانتظار |
| `stats().joinedQueue(...)` | الطابور +1، وسجل مدة تسوقه |
| `waiting.add(c);` | ضيفه لقايمة الرسم |
| `arrangeQueue();` | رتب الخط على الشاشة |

### `startCheckout` (أهم function)

<div dir="ltr">

```java
void startCheckout(Customer c) {
    waiting.remove(c);
    c.waitingTime = time() - c.queueEntryTime;
    c.station = stats().startService(time(), c.waitingTime);
    c.checkoutTime = DemandGenerator.checkoutTime(avgCheckoutMinutes, c.checkoutFactor,
            c.numberOfItems, avgItems, STATION_FACTOR[c.station]);
    c.state = "Checkout";
    c.moveToInTime(215 + c.station * 112 + 43, 692, Math.max(0.01, Math.min(0.3, c.checkoutTime)));
    arrangeQueue();
}
```

</div>

| السطر | الشرح |
|---|---|
| `waiting.remove(c);` | شيله من الطابور المرسوم |
| `c.waitingTime = time() - c.queueEntryTime;` | **معادلة وقت الانتظار** |
| `c.station = stats().startService(...)` | سجل البداية، وخد رقم أقل كاشير فاضي |
| `c.checkoutTime = ...` | احسب مدة الحساب بالمعادلة |
| `c.state = "Checkout";` | حالته |
| `c.moveToInTime(...)` | امشي للكاونتر |
| `arrangeQueue();` | اللي ورا يتقدموا |

### `finishCheckout` و `walkOut` و `customerLeaves`

<div dir="ltr">

```java
void finishCheckout(Customer c) {
    stats().finishService(time(), c.station);
}
```

</div>

<div dir="ltr">

```java
void walkOut(Customer c) {
    c.state = "Leaving";
    c.moveToInTime(1146, 692, 0.5);
}
```

</div>

<div dir="ltr">

```java
void customerLeaves(Customer c) {
    c.state = "Exited";
    c.totalTimeInStore = time() - c.arrivalTime;
    stats().customerExited(time(), c.totalTimeInStore);
}
```

</div>

- الأولى: الكاشير رجع فاضي و `checkoutDone` زاد.
- التانية: امشي لباب الخروج في نص دقيقة.
- التالتة: **الوقت الكلي = دلوقتي − وقت الوصول**، وسجله.

## 5.5 الـ Events

**Event** = حاجة بتحصل في وقت معين أو بشكل متكرر.

**[في المشروع]** event واحد اسمه `animationTick`:

| الإعداد | القيمة |
|---|---|
| Trigger type | Timeout |
| Mode | Cyclic (متكرر) |
| كل | 0.25 دقيقة |
| Action | `tick();` |

<div dir="ltr">

```java
void tick() {
    for (Customer c : customers)
        if ("Shopping".equals(c.state))
            walkToShelf(c);
    if (time() >= nextSampleTime - 1e-9) {
        sample();
        nextSampleTime += 1;
    }
}
```

</div>

- كل ربع دقيقة: كل زبون بيتسوق ممكن يتحرك للقسم اللي بعده.
- كل دقيقة كاملة: خد "قراءة" (`sample`). الـ `1e-9` رقم صغير جدا لتفادي أخطاء الكسور في الكمبيوتر.

**[نظري]** كل بلوك برضه بيشتغل بأحداث داخلية (وصول، انتهاء تأخير)، والـ AnyLogic engine بيقفز من حدث للي بعده. ده معنى **Discrete Event**.

## 5.6 إزاي الـ Java بتشتغل جوه AnyLogic؟

AnyLogic بياخد الـ model كله ويحوله لكود Java ويعمله **Build** (compile) وبعدين يشغله. عشان كده أي غلطة في سطر Java بتظهر كـ error وقت الـ Build (زرار F7).

`(Customer) agent` دي اسمها **casting**: البلوك شايف `agent` عام، وإحنا بنقوله "ده زبون" عشان نقدر نقرأ صفاته.

---

<a id="part6"></a>

# Part 6 — شرح الـ Dashboard

![Dashboard](screenshots/02_dashboard.png)

الصورة دي نهاية يوم عادي (3 كاشيرات، 30 زبون/ساعة، seed 42).

## 6.1 يعني إيه Dashboard و KPI؟

**Dashboard** = لوحة بتعرض أهم الأرقام في مكان واحد، زي تابلوه العربية.

**KPI** = Key Performance Indicator = مؤشر أداء رئيسي: رقم بيقولك الشغل ماشي كويس ولا لأ.

## 6.2 الـ KPI Cards التسعة

| الكارت | الـ Java اللي وراه | معناه | قيمته في الصورة |
|---|---|---|---|
| Total Entered | `stats().entered()` | كل اللي دخلوا | 360 |
| Currently Inside | `stats().inside()` | لسه جوه | 9 |
| Completed Checkout | `stats().checkoutDone()` | خلصوا الحساب | 351 |
| Avg Waiting Time | `stats().averageWait()` | متوسط الانتظار | 0.17 |
| Avg Shopping Time | `stats().averageShopping()` | متوسط التسوق | 11.96 |
| Avg Time in Store | `stats().averageTimeInStore()` | متوسط الوقت الكلي | 15.59 |
| Maximum Queue Length | `stats().maxQueueLength(time())` | أطول طابور حصل | 4 |
| Cashier Utilization | `stats().averageUtilization(time())` | نسبة انشغال الكاشيرات | 48.0% |
| Total Served (left store) | `stats().exited()` | خرجوا من المحل | 351 |

**فرق مهم:** "Completed Checkout" = خلص دفع. "Total Served" = وصل باب الخروج. بينهم نص دقيقة مشي.

## 6.3 المعادلات بأمثلة

### Currently Inside

<div dir="ltr">

```text
inside = entered - exited = 360 - 351 = 9
```

</div>

### Average waiting time

<div dir="ltr">

```text
averageWait = sum of waiting times / customers who started checkout
```

</div>

**مثال:** 4 زباين استنوا 0، 0، 1، 3 دقايق → `(0+0+1+3)/4 = 1.0`.

خلي بالك: اللي **لسه** واقف في الطابور مش داخل في المتوسط.

### Maximum queue length

أكبر عدد وقف في الطابور **لمدة أكبر من صفر**. الزبون اللي لقى كاشير فاضي بيعدي على البلوك في زمن صفر، فمش بيتحسب طابور.

### Average queue length (متوسط موزون بالزمن)

**مثال:** على 10 دقايق: الطابور 0 لمدة 5، و 2 لمدة 3، و 1 لمدة 2:

<div dir="ltr">

```text
(0x5 + 2x3 + 1x2) / 10 = 8 / 10 = 0.8
```

</div>

### Cashier utilization

<div dir="ltr">

```text
utilization = busy time / open time x 100
```

</div>

**مثال:** 3 كاشيرات مفتوحين 10 دقايق (يعني 30 دقيقة متاحة)، واشتغلوا 8 و 5 و 2:

<div dir="ltr">

```text
(8+5+2) / 30 x 100 = 50%
```

</div>

### Total served و Throughput

<div dir="ltr">

```text
throughput = checkoutDone x 60 / time
           = 351 x 60 / 720 = 29.25 customers per hour
```

</div>

## 6.4 الأرقام بتتربط بالشاشة إزاي؟

كل نص على الشاشة ليه خانة **Text** فيها تعبير Java، و AnyLogic بيعيد تنفيذه كل ما يرسم الشاشة. مثلا كارت الانتظار:

<div dir="ltr">

```java
String.format(java.util.Locale.US, "%.2f", stats().averageWait())
```

</div>

| الجزء | معناه |
|---|---|
| `stats().averageWait()` | هات المتوسط |
| `"%.2f"` | رقمين بعد العلامة |
| `Locale.US` | أرقام إنجليزي بنقطة (الويندوز العربي كان بيطلعها أرقام عربي) |

نفس الفكرة في لون الكاشير (خانة **Fill color**):

<div dir="ltr">

```java
Color stationColor(int i) {
    if (!stats().isOpen(i))
        return new Color(0x9CA3AF);
    return new Color(stats().isBusy(i) ? 0xDC2626 : 0x16A34A);
}
```

</div>

- مقفول → رمادي. مشغول → أحمر. فاضي → أخضر.

والسلسلة كلها:

```mermaid
flowchart LR
    A["حدث في البلوك<br/>onEnter"] --> B["function في Main"]
    B --> C["StoreStats<br/>يحدّث الأرقام"]
    C --> D["Text / Chart<br/>على الشاشة"]
```

## 6.5 الرسوم البيانية (Charts)

| # | العنوان | النوع | مصدر البيانات |
|---|---|---|---|
| 1 | Customer arrivals (last 60 min) | Time plot | `dsArrivals` |
| 2 | Queue length | Time plot | `dsQueue` |
| 3 | Utilization by station | Bar chart | `stats().utilization(i, time())` |
| 4 | Average waiting time | Time plot | `dsWait` |
| 5 | Throughput (cumulative) | Time plot (خطين) | `dsEntered`, `dsServed` |

**DataSet** = جدول نقط (وقت، قيمة). **Time plot** بيرسم النقط دي. **Bar chart** بيعرض قيمة حالية كعمود، وإعداده يتحدث كل 5 دقايق محاكاة.

## 6.6 الـ charts بتتحدث إزاي؟

كل دقيقة محاكاة `tick()` بتنادي `sample()`:

<div dir="ltr">

```java
void sample() {
    while (!recentArrivals.isEmpty() && recentArrivals.peek() <= time() - 60)
        recentArrivals.poll();
    dsArrivals.add(time(), recentArrivals.size());
    dsQueue.add(time(), stats().queueLength());
    dsWait.add(time(), stats().averageWait());
    dsEntered.add(time(), stats().entered());
    dsServed.add(time(), stats().checkoutDone());
    checkConsistency();
}
```

</div>

| السطر | الشرح |
|---|---|
| `while (...) recentArrivals.poll();` | امسح أي وصول أقدم من 60 دقيقة |
| `dsArrivals.add(time(), ...)` | نقطة: (دلوقتي، عدد الوصول في آخر ساعة) |
| `dsQueue.add(...)` | طول الطابور دلوقتي |
| `dsWait.add(...)` | متوسط الانتظار لحد دلوقتي |
| `dsEntered.add` / `dsServed.add` | الداخلين والمخلصين تراكمي |
| `checkConsistency();` | افحص إن الأرقام مظبوطة |

**ملحوظة:** رسمة 2 بتاخد "صورة" كل دقيقة، فممكن طابور قصير جدا بين صورتين ما يظهرش، لكن كارت **Maximum Queue Length** بيمسكه.

## 6.7 لوحة "More statistics"

أقصى انتظار، متوسط طول الطابور، الـ throughput، وكام واحد دلوقتي بيتسوق / مستني / بيحاسب / خارج، وعدد **Consistency errors** (المفروض صفر دايما).

## 6.8 أزرار التحكم

| التحكم | المدى | الكود |
|---|---|---|
| Start | | `getEngine().run();` |
| Pause | | `getEngine().pause();` |
| Reset | | `resetSimulation();` |
| Cashiers | 1 – 8 | `setCashierCount((int) Math.round(value));` |
| Arrivals | 1 – 120 | `arrivalRatePerHour = Math.round(value);` |
| Avg shopping | 1 – 40 | `avgShoppingMinutes = Math.round(value);` |
| Avg checkout | 1 – 10 | `avgCheckoutMinutes = Math.round(value * 2) / 2.0;` |
| Speed | 1 – 60 | `setSpeed((int) Math.round(value));` |

`value` = مكان الـ slider. و Reset بيرجّع **القيم الافتراضية**.

امتى التغيير يبان؟ الكاشيرات والسرعة فورا. معدل الوصول بعد الزبون الجاي المتحدد. التسوق للزباين الجديدة. الحساب لأي حساب يبدأ بعدها.

---

<a id="part7"></a>

# Part 7 — تجارب المحاكاة (Experiments)

## 7.1 مفاهيم

**Run** = تشغيلة كاملة واحدة (يوم 720 دقيقة).

**Random seed** = رقم بداية "ماكينة الأرقام العشوائية". نفس الـ seed → نفس سلسلة الأرقام → **نفس اليوم بالظبط**. seed مختلف → يوم مختلف.

**[في المشروع]** العشوائية بتاعة الزباين جاية من `randomSeed` (القيمة 42) جوه `DemandGenerator`.

**ليه نشغل كذا مرة؟** يوم واحد ممكن يكون "محظوظ" أو "زحمة صدفة". بنشغل 10 أيام (seeds من 42 لـ 51) وناخد المتوسط. كل تكرار اسمه **Replication**.

**Common Random Numbers:** السيناريوهات بتستخدم نفس الـ seeds، فبنقارن 3 و 5 كاشيرات على **نفس الزباين**.

| Experiment | عدد الـ runs | الهدف | بيكتب ملف؟ |
|---|---|---|---|
| `Simulation` | 1 | العرض والفهم | لأ |
| `ScenarioComparison` | 60 | المقارنة | `Scenario_Results.csv` |
| `ValidationTests` | 8 | التأكد من الصحة | `Validation_Report.txt`, `Validation_Results.csv` |

التانيين نوعهم **Parameter Variation**: نفس الـ model بـ parameters مختلفة كل run.

> خلي بالك: تشغيل التجربتين دول **بيكتب فوق** ملفات النتائج القديمة. بنفس الـ seeds المفروض تطلع نفس الأرقام.

## 7.2 تشغل `Simulation` خطوة خطوة

1. افتح AnyLogic ← File ← Open ← `SmartSupermarketSimulation.alp`.
2. دوس السهم الصغير جنب زرار **Run** الأخضر.
3. اختار `SmartSupermarketSimulation / Simulation`. (**الترتيب في القايمة بيتغير** حسب آخر تشغيل، فاقرا الاسم.)
4. المحاكاة بتبدأ لوحدها.
5. جرّب: زود Arrivals لـ 80 وشوف الطابور، وبعدين زود Cashiers لـ 5.
6. دوس **Dashboard** و **Process logic** فوق.
7. عشان تقفز للنهاية: زرار fast-forward في شريط AnyLogic تحت.

لو الويندوز Firewall سأل عن OpenJDK: المشروع اشتغل عندنا بعد ما دوسنا **Cancel**.

## 7.3 تشغل `ScenarioComparison`

1. من قايمة Run اختار `ScenarioComparison`.
2. هتفتح شاشة فيها جدول أصفار.
3. دوس زرار التشغيل ▶ تحت على الشمال.
4. استنى لحد "Runs finished: 60 of 60".
5. اقرأ الجدول والـ 4 رسوم، وملف `Scenario_Results.csv` (يتفتح بـ Excel).

![Scenario comparison](screenshots/05_scenario_comparison.png)

**التجربة بتعرف منين إعدادات كل run؟** بـ 3 تعبيرات، و `index` هو رقم الـ run:

<div dir="ltr">

```java
Scenario.ofRun(index).cashiers
Scenario.ofRun(index).arrivalsPerHour
Scenario.seedOf(index)
```

</div>

وبعد كل run:

<div dir="ltr">

```java
results[(int) (completedRuns)] = root.resultValues();
completedRuns++;
```

</div>

يعني: خد 15 رقم من الـ run ده (`root` = الـ `Main` بتاع الـ run) وخزنهم في صف.

## 7.4 تشغل `ValidationTests`

1. من قايمة Run اختار `ValidationTests` ثم ▶.
2. المفروض تشوف 10 سطور **PASS**.

![Validation](screenshots/06_validation_tests.png)

| الاختبار | الكاشيرات | الزباين/ساعة | بيتأكد من إيه |
|---|---|---|---|
| T1 | 3 | 0 | مفيش زباين = كل حاجة صفر ومفيش قسمة على صفر |
| T2 | 3 | 2 | طلب قليل = تقريبا مفيش طابور |
| T3 | 3 | 90 | زحمة = طابور وانتظار أكبر |
| T4a/b/c | 1/3/5 | 30 | كاشيرات أكتر = انتظار أقل وانشغال أقل |
| T6a/b | 3 | 30 | تكرار نفس الـ seed = نفس النتيجة بالظبط |

(مفيش T5 كـ run منفصل: فحوصات الـ consistency بتتعمل على **كل** الـ runs.)

**Verification** معناها "هل الـ model شغال زي ما قصدنا؟". **Validation** الحقيقية معناها "هل بيطابق الواقع؟" ودي **ما عملناهاش** لأن مفيش بيانات من محل حقيقي، رغم إن اسم التجربة ValidationTests.

---

<a id="part8"></a>

# Part 8 — تحليل السيناريوهات

## 8.1 السيناريوهات

| السيناريو | الكاشيرات | الزباين/ساعة |
|---|---|---|
| S1 Normal Day | 3 | 30 |
| S2 Peak Hours | 3 | 50 |
| S3 More Cashiers | 5 | 30 |
| S4 High Demand | 3 | 75 |
| S5 Peak + 5 Cashiers | 5 | 50 |
| S6 High Demand + 5 Cashiers | 5 | 75 |

## 8.2 النتائج الفعلية (متوسط 10 runs)

| السيناريو | Served | Avg wait | Max wait | Max queue | Utilization | Time in store | Unserved |
|---|---|---|---|---|---|---|---|
| S1 | 349.2 | 0.22 | 3.62 | 4.0 | 47.2% | 15.59 | 5.6 |
| S2 | 574.6 | 1.61 | 9.05 | 9.8 | 79.1% | 17.04 | 16.5 |
| S3 | 349.2 | 0.01 | 0.65 | 1.6 | 28.3% | 15.37 | 5.6 |
| S4 | 708.5 | 65.00 | 130.59 | 164.2 | 97.9% | 80.18 | 179.5 |
| S5 | 576.8 | 0.09 | 2.58 | 4.5 | 47.4% | 15.52 | 14.5 |
| S6 | 869.4 | 0.50 | 5.30 | 9.4 | 72.0% | 15.96 | 18.8 |

الأزمنة بالدقايق. **Unserved** = اللي لسه جوه المحل وقت القفل (حتى لو بيتسوقوا).

**دي نتائج محاكاة مبنية على افتراضات، مش قياسات من الواقع.**

## 8.3 ليه النتائج بتتغير؟ فكرة الـ Offered Load

كل زبون محتاج 3 دقايق من كاشير في المتوسط:

<div dir="ltr">

```text
offered load = arrival rate x checkout time

30/hour x 3 min =  90 busy minutes per hour = 1.50 cashiers
50/hour x 3 min = 150 busy minutes per hour = 2.50 cashiers
75/hour x 3 min = 225 busy minutes per hour = 3.75 cashiers
```

</div>

لو الشغل المطلوب **أكبر من** عدد الكاشيرات، الطابور بيكبر ومش هيخلص.

| الحالة | المطلوب | المتاح | النتيجة |
|---|---|---|---|
| 30 مع 3 | 1.5 | 3 | مرتاحين (حوالي 50%) |
| 50 مع 3 | 2.5 | 3 | ماشية بالعافية (حوالي 80%) |
| 75 مع 3 | 3.75 | 3 | **انهيار** |
| 75 مع 5 | 3.75 | 5 | كويس (حوالي 75%) |

## 8.4 المقارنات

### 3 كاشيرات vs 5 كاشيرات

| الطلب | الانتظار بـ 3 | الانتظار بـ 5 | الانشغال بـ 3 → 5 |
|---|---|---|---|
| 30 | 0.22 | 0.01 | 47% → 28% |
| 50 | 1.61 | 0.09 | 79% → 47% |
| 75 | 65.00 | 0.50 | 98% → 72% |

- في اليوم العادي: وفرنا حوالي 13 ثانية بس للزبون، ودفعنا 2 كاشير زيادة قاعدين فاضيين. **مش مستاهلة.**
- في الزحمة العالية: الفرق بين محل شغال ومحل واقف.

### Normal vs Peak demand (بـ 3 كاشيرات)

الزباين زادت من 30 لـ 50 (يعني +67%)، لكن الانتظار زاد من 0.22 لـ 1.61 (**أكتر من 7 أضعاف**).

**ليه الزيادة مش خطية؟** لأن مع العشوائية، لما الكاشيرات تقرب تبقى مشغولة طول الوقت مفيش "وقت فاضي" يمتصوا بيه أي موجة زباين، فالتأخير بيتراكم.

### سلوك الطابور

- S1: طابور بيظهر ويختفي بسرعة.
- S2: طوابير متكررة، أقصاها حوالي 10.
- S4: بيكبر طول اليوم ومش بينزل.

## 8.5 الخلاصة

| الطلب | التوصية (من اللي اختبرناه) |
|---|---|
| حوالي 30/ساعة | 3 كاشيرات |
| حوالي 50/ساعة | 3 تكفي لو أقصى انتظار 9 دقايق مقبول، وإلا 5 |
| حوالي 75/ساعة | 5 كاشيرات |

4 كاشيرات **ما اختبرناهاش**، فما تقولش إنها "الأفضل".

## 8.6 إيه الافتراض وإيه الحقيقة؟

| الحاجة | تصنيفها |
|---|---|
| متوسط وصول 30، تسوق 12، حساب 3، حاجات 8 | **[افتراض]** من مواصفات المشروع |
| شكل التوزيعات (Exponential, Triangular, Poisson) | **[افتراض]** |
| محدش بيزهق ويمشي، ومفيش بريك للكاشير | **[افتراض]** |
| سرعة كل كاشير | **[افتراض]** |
| أرقام الجدول 8.2 | **ناتج فعلي** للـ model، مش للواقع |
| إن الانتظار بيزيد بسرعة قرب السعة القصوى | **[نظري]** معروف في Queueing Theory |

---

<a id="part9"></a>

# Part 9 — فهم الـ Java بالتفصيل

الـ functions بتاعة رحلة الزبون اتشرحت في Part 5. هنا كارت لكل method مهمة.

## 9.1 `StoreStats` — محاسب المحل

فكرته: عنده **عدادات** و**مجاميع**، وكل حدث بيحدّثها.

<div dir="ltr">

```java
private final boolean[] busy;
private final double[] busyTime;
private final double[] openTime;
private int cashiers;
private double lastTime;

private int entered;
private int shoppingDone;
private int serviceStarted;
private int checkoutDone;
private int exited;

private int queueLength;
private int maxQueueLength;
private double queueArea;

private double shoppingSum;
private double waitSum;
private double waitMax;
private double totalTimeSum;
```

</div>

| المتغيرات | معناها |
|---|---|
| `busy[]` | لكل كاشير: مشغول؟ |
| `busyTime[]`, `openTime[]` | لكل كاشير: اشتغل قد إيه / كان مفتوح قد إيه |
| `entered`...`exited` | عدادات المراحل |
| `queueArea` | (طول الطابور × الزمن) متجمّع |
| `waitSum`, `shoppingSum`, `totalTimeSum` | مجاميع للمتوسطات |

`private` يعني محدش من بره يعدلها مباشرة، لازم عن طريق methods. ده اسمه **Encapsulation**.

### `advance`

| البند | |
|---|---|
| الهدف | تحسب الزمن اللي فات من آخر حدث وتضيفه |
| Input | `now` الوقت الحالي |
| Return | لا شيء |
| بتتنادى من | كل method بتغير الحالة |

<div dir="ltr">

```java
/** Integrates the state that held since the previous call. */
public void advance(double now) {
    double dt = now - lastTime;
    if (dt <= 0)
        return;
    queueArea += queueLength * dt;
    // Only a queue that lasted a positive time counts: a customer who finds a
    // free cashier passes through the queue block in zero time.
    maxQueueLength = Math.max(maxQueueLength, queueLength);
    for (int i = 0; i < busy.length; i++) {
        if (busy[i])
            busyTime[i] += dt;
        if (isOpen(i))
            openTime[i] += dt;
    }
    lastTime = now;
}
```

</div>

| السطر | الشرح |
|---|---|
| `dt = now - lastTime` | فات قد إيه |
| `if (dt <= 0) return;` | لو مفيش زمن فات، خلاص |
| `queueArea += queueLength * dt` | للمتوسط الموزون |
| `maxQueueLength = max(...)` | حدّث أقصى طابور |
| اللوب | لكل كاشير: زود وقت الشغل لو مشغول، ووقت الفتح لو مفتوح |
| `lastTime = now` | افتكر الوقت ده |

**مثال:** آخر حدث الدقيقة 10، دلوقتي 13، الطابور 2 وكاشير واحد مشغول → `queueArea` يزيد 6، و `busyTime` بتاعه يزيد 3.

### `startService`

| البند | |
|---|---|
| الهدف | زبون خرج من الطابور وبدأ الحساب |
| Inputs | `now`, `waited` (انتظر قد إيه) |
| Return | `int` رقم الكاشير (0 = C1) |
| بتتنادى من | `startCheckout` |

<div dir="ltr">

```java
/** Takes the customer out of the queue and returns the station that serves them. */
public int startService(double now, double waited) {
    advance(now);
    queueLength--;
    serviceStarted++;
    waitSum += waited;
    waitMax = Math.max(waitMax, waited);
    int station = freeStation();
    busy[station] = true;
    return station;
}
```

</div>

| السطر | الشرح |
|---|---|
| `advance(now)` | سجل اللي فات **قبل** ما تغير الحالة |
| `queueLength--` | الطابور نقص |
| `waitSum += waited` | للمتوسط |
| `waitMax = max(...)` | أقصى انتظار |
| `freeStation()` | أول كاشير فاضي |
| `busy[station] = true` | بقى مشغول |

**مثال:** C1 مشغول و C2 فاضي → ترجع `1`.

### `customerEntered`, `joinedQueue`, `finishService`, `customerExited`

| Method | Inputs | بتعمل | بتتنادى من |
|---|---|---|---|
| `customerEntered` | `now` | `entered++` | `customerArrives` |
| `joinedQueue` | `now`, `shoppingDuration` | `queueLength++` ومجموع التسوق | `joinQueue` |
| `finishService` | `now`, `station` | الكاشير فاضي، `checkoutDone++` | `finishCheckout` |
| `customerExited` | `now`, `timeInStore` | `exited++` ومجموع الوقت | `customerLeaves` |

كلهم `void`.

<div dir="ltr">

```java
public void joinedQueue(double now, double shoppingDuration) {
    advance(now);
    shoppingDone++;
    shoppingSum += shoppingDuration;
    queueLength++;
}
```

</div>

<div dir="ltr">

```java
public void finishService(double now, int station) {
    advance(now);
    busy[station] = false;
    checkoutDone++;
}
```

</div>

### `setCashiers` و `isOpen`

| البند | |
|---|---|
| الهدف | تغيير عدد الكاشيرات المفتوحة |
| Inputs | `now`, `count` |
| بتتنادى من | `setCashierCount` (الـ slider) |

<div dir="ltr">

```java
/** A closing station finishes its current customer before it stops counting as open. */
public void setCashiers(double now, int count) {
    advance(now);
    cashiers = clampCashiers(count);
}
```

</div>

<div dir="ltr">

```java
private int clampCashiers(int count) {
    return Math.max(1, Math.min(busy.length, count));
}
```

</div>

<div dir="ltr">

```java
public boolean isOpen(int station) { return station < cashiers || busy[station]; }
```

</div>

- `clampCashiers` بتحبس الرقم بين 1 و 8: لو دخلت 20 تبقى 8، ولو 0 تبقى 1.
- `isOpen`: الكاشير مفتوح لو رقمه أقل من العدد **أو** لسه مشغول بزبون.

### `utilization` و `averageUtilization`

| البند | |
|---|---|
| الهدف | نسبة الانشغال |
| Inputs | رقم الكاشير (في الأولى) و `now` |
| Return | `double` من 0 لـ 100 |
| بتتنادى من | الكروت، الـ bar chart، النص تحت كل كاشير، `resultValues` |

<div dir="ltr">

```java
/** Busy time / open time x 100 for one station; 0 if it was never open. */
public double utilization(int station, double now) {
    return 100 * ratio(busyUntil(station, now), openUntil(station, now));
}
```

</div>

<div dir="ltr">

```java
/** Total busy time / total open time x 100 over all stations. */
public double averageUtilization(double now) {
    double b = 0, o = 0;
    for (int i = 0; i < busy.length; i++) {
        b += busyUntil(i, now);
        o += openUntil(i, now);
    }
    return 100 * ratio(b, o);
}
```

</div>

<div dir="ltr">

```java
private static double ratio(double a, double b) { return b > 0 ? a / b : 0; }
```

</div>

`ratio` بتحمينا من **القسمة على صفر**: لو المقام صفر ترجع 0. و `b > 0 ? a / b : 0` معناها "لو b أكبر من 0 اقسم، وإلا 0".

**ليه الدوال دي "للقراءة بس"؟** الشاشة بتناديها آلاف المرات. لو كانت بتغير الأرقام، نتيجة المحاكاة كانت هتتأثر بالرسم. ده كان فعلا bug وإحنا بنبني، واتصلح وله اختبار.

## 9.2 `DemandGenerator` — ماكينة العشوائية

عنده **5 سلاسل عشوائية منفصلة** (وصول، حاجات، أقسام، تسوق، حساب)، كلها طالعة من الـ seed.

### `nextInterarrival`

| البند | |
|---|---|
| الهدف | الزمن لحد الزبون الجاي |
| Input | `ratePerHour` |
| Return | `double` دقايق |
| بتتنادى من | بلوك `source` |

<div dir="ltr">

```java
/** Exponential time to the next arrival (Poisson arrivals), in minutes. */
public double nextInterarrival(double ratePerHour) {
    double u = arrivals.nextDouble();
    if (ratePerHour <= 0)
        return NO_ARRIVALS;
    return -Math.log(1 - u) * 60.0 / ratePerHour;
}
```

</div>

`u` رقم عشوائي من 0 لـ 1. المعادلة دي اسمها **inverse transform** للـ Exponential. ولو المعدل صفر بترجع رقم ضخم جدا = "محدش جاي".

### `nextItems`

| البند | |
|---|---|
| Input | `mean` (8) |
| Return | `int` من 1 وطالع |
| بتتنادى من | `customerArrives` |

<div dir="ltr">

```java
/** 1 + Poisson(mean - 1), so every customer has at least one item. */
public int nextItems(double mean) {
    double limit = Math.exp(-Math.max(0, mean - 1));
    double product = items.nextDouble();
    int n = 0;
    while (product > limit) {
        product *= items.nextDouble();
        n++;
    }
    return 1 + n;
}
```

</div>

بتولد رقم **Poisson** بمتوسط 7 (بضرب أرقام عشوائية لحد ما الناتج يصغر عن حد معين) وتزود 1، فمفيش زبون بصفر حاجة.

### `nextSections`

| البند | |
|---|---|
| Input | عدد الأقسام (5) |
| Return | `int[]` أرقام الأقسام مرتبة |

<div dir="ltr">

```java
/** Between one and three different shop sections, in walking order. */
public int[] nextSections(int sectionCount) {
    int wanted = 1 + sections.nextInt(3);
    boolean[] chosen = new boolean[sectionCount];
    for (int picked = 0; picked < wanted;) {
        int s = sections.nextInt(sectionCount);
        if (!chosen[s]) {
            chosen[s] = true;
            picked++;
        }
    }
    int[] route = new int[wanted];
    for (int s = 0, k = 0; s < sectionCount; s++)
        if (chosen[s])
            route[k++] = s;
    return route;
}
```

</div>

1. `wanted` = 1 أو 2 أو 3.
2. اختار أقسام عشوائية من غير تكرار.
3. رجّعها مرتبة. مثال: `{1, 3}`.

### `nextShoppingTime` و `nextCheckoutFactor`

<div dir="ltr">

```java
/** Triangular(0.4, 0.9, 1.7) x mean, whose expected value is the mean. */
public double nextShoppingTime(double mean) {
    return mean * triangular(shopping.nextDouble(), 0.4, 0.9, 1.7);
}
```

</div>

<div dir="ltr">

```java
/** Triangular(0.6, 1.0, 1.4) with expected value 1: how slow this checkout is. */
public double nextCheckoutFactor() {
    return triangular(checkout.nextDouble(), 0.6, 1.0, 1.4);
}
```

</div>

**Triangular(min, mode, max)** = توزيع مثلثي: أقل قيمة، أشيع قيمة، أقصى قيمة.

<div dir="ltr">

```text
mean = 12 minutes
shortest    = 12 x 0.4 =  4.8
most likely = 12 x 0.9 = 10.8
longest     = 12 x 1.7 = 20.4
average     = (0.4 + 0.9 + 1.7) / 3 = 1.0  ->  12
```

</div>

### `checkoutTime`

| البند | |
|---|---|
| Inputs | متوسط الحساب، العامل العشوائي، عدد الحاجات، متوسط الحاجات، معامل الكاشير |
| Return | `double` دقايق |
| بتتنادى من | `startCheckout` |

<div dir="ltr">

```java
/**
 * Checkout duration: half is fixed (greeting, payment), half grows with the basket.
 * Its expected value is meanCheckout x stationFactor.
 */
public static double checkoutTime(double meanCheckout, double randomFactor, int itemCount,
        double meanItems, double stationFactor) {
    double basket = 0.5 + 0.5 * itemCount / Math.max(1, meanItems);
    return meanCheckout * randomFactor * basket * stationFactor;
}
```

</div>

`static` يعني بتتنادى على الـ class نفسه (`DemandGenerator.checkoutTime`) من غير كائن. المثال في 3.7 نتيجته 4.95 دقيقة.

## 9.3 `Scenario`

| Method | Input | Return | الهدف |
|---|---|---|---|
| `all()` | لا شيء | `Scenario[]` | الـ 6 سيناريوهات |
| `scenarioOf(run)` | رقم الـ run | `int` | أنهي سيناريو |
| `seedOf(run)` | رقم الـ run | `long` | أنهي seed |
| `ofRun(run)` | رقم الـ run | `Scenario` | السيناريو نفسه |

<div dir="ltr">

```java
public static Scenario[] all() {
    return new Scenario[] {
            new Scenario("S1 Normal Day", 3, 30),
            new Scenario("S2 Peak Hours", 3, 50),
            new Scenario("S3 More Cashiers", 5, 30),
            new Scenario("S4 High Demand", 3, 75),
            new Scenario("S5 Peak + 5 Cashiers", 5, 50),
            new Scenario("S6 High Demand + 5 Cashiers", 5, 75),
    };
}
```

</div>

<div dir="ltr">

```java
/** Run index of a Parameter Variation experiment to scenario number. */
public static int scenarioOf(int run) { return run / REPLICATIONS; }
```

</div>

<div dir="ltr">

```java
public static long seedOf(int run) { return BASE_SEED + run % REPLICATIONS; }
```

</div>

**مثال:** run رقم 23: `23 / 10 = 2` → S3 (العد من 0). `42 + 23 % 10 = 45`. (`%` = باقي القسمة.)

## 9.4 باقي functions الـ `Main`

### `arrangeQueue`

بتتنادى من `joinQueue` و `startCheckout`. بترسم الطابور متعرج، 27 مكان في الصف.

<div dir="ltr">

```java
void arrangeQueue() {
    // snake-shaped line, 27 places per row; the head of the queue is at the lower left
    for (int k = 0; k < waiting.size(); k++) {
        int place = Math.min(k, 107);
        int row = place / 27;
        int col = row % 2 == 0 ? place % 27 : 26 - place % 27;
        waiting.get(k).moveToInTime(180 + col * 35.5, 588 - row * 24, 0.2);
    }
}
```

</div>

**مثال:** الزبون رقم 30 في الترتيب (k = 30): `row = 1`، صف فردي فالاتجاه معكوس: `col = 26 - 3 = 23`.

### `setCashierCount`

<div dir="ltr">

```java
void setCashierCount(int n) {
    numCashiers = Math.max(1, Math.min(MAX_STATIONS, n));
    stats().setCashiers(time(), numCashiers);
    cashiers.set_capacity(numCashiers);
}
```

</div>

3 خطوات: احبس الرقم بين 1 و 8، بلّغ الإحصائيات، وغير سعة الـ ResourcePool.

### `setSpeed`

<div dir="ltr">

```java
void setSpeed(int minutesPerSecond) {
    speed = Math.max(1, minutesPerSecond);
    getEngine().setRealTimeMode(true);
    getEngine().setRealTimeScale(speed);
}
```

</div>

### `resetSimulation`

<div dir="ltr">

```java
void resetSimulation() {
    // Restart the whole experiment from time 0 with its default parameters, then show the new Main.
    // A separate thread is needed because stop() destroys this agent.
    final com.anylogic.engine.ExperimentSimulation<?> experiment = (com.anylogic.engine.ExperimentSimulation<?>) getExperiment();
    final com.anylogic.engine.gui.IExperimentHost host = getExperimentHost();
    new Thread(new Runnable() {
        public void run() {
            experiment.stop();
            experiment.run();
            host.setPresentable(experiment.getEngine().getRoot());
        }
    }).start();
}
```

</div>

وقّف التجربة، شغلها من أول، واعرض الـ `Main` الجديد. محتاجين **Thread** منفصل لأن `stop()` بتمسح الـ agent اللي الكود شغال منه. ده أكثر كود "متقدم" في المشروع.

### `checkConsistency`

بتتنادى من `sample` كل دقيقة. بتقارن أرقام `StoreStats` بالأعداد الحقيقية جوه البلوكات.

<div dir="ltr">

```java
void checkConsistency() {
    // compares the statistics with what the flowchart blocks actually hold
    StoreStats s = stats();
    int inBlocks = shopping.size() + checkoutQueue.size() + checkoutService.size() + leaving.size();
    boolean ok = source.count() == s.entered()
            && exit.count() == s.exited()
            && s.entered() == s.inside() + s.exited()
            && inBlocks == s.inside()
            && customers.size() == s.inside()
            && checkoutQueue.size() == s.queueLength()
            && checkoutService.size() == s.busyCount()
            && s.checkoutDone() <= s.entered()
            && s.averageUtilization(time()) <= 100.0000001;
    consistencyChecks++;
    if (!ok) {
        consistencyErrors++;
        traceln("Consistency error at t=" + time() + ": entered=" + s.entered() + " exited=" + s.exited()
                + " inBlocks=" + inBlocks + " population=" + customers.size() + " queue=" + checkoutQueue.size()
                + "/" + s.queueLength() + " busy=" + checkoutService.size() + "/" + s.busyCount());
    }
}
```

</div>

أهم قاعدة: `entered == inside + exited` (مفيش زبون بيختفي)، و `&&` معناها "و"، فلازم **كل** الشروط تتحقق.

### `resultValues`

بتتنادى من الـ experiments بعد كل run، وبترجع `double[]` من 15 رقم.

<div dir="ltr">

```java
double[] resultValues() {
    StoreStats s = stats();
    double now = time();
    return new double[] { s.entered(), s.checkoutDone(), s.exited(), s.inside(), s.queueLength(),
            s.averageWait(), s.maxWait(), s.averageQueueLength(now), s.maxQueueLength(now),
            s.averageUtilization(now), s.averageShopping(), s.averageTimeInStore(),
            s.throughputPerHour(now), consistencyErrors, consistencyChecks };
}
```

</div>

## 9.5 مين بينادي مين؟

| مين بينادي | إمتى | الـ function | وهي بتنادي كمان |
|---|---|---|---|
| `source` | onExit | `customerArrives` | `stats().customerEntered` |
| `shopping` | onEnter | `walkToShelf` | |
| `checkoutQueue` | onEnter | `joinQueue` | `stats().joinedQueue`, `arrangeQueue` |
| `checkoutQueue` | onSeizeUnit | `startCheckout` | `stats().startService`, `arrangeQueue` |
| `releaseCashier` | onEnter | `finishCheckout` | `stats().finishService` |
| `leaving` | onEnter | `walkOut` | |
| `exit` | onEnter | `customerLeaves` | `stats().customerExited` |
| `animationTick` | كل 0.25 دقيقة | `tick` | `walkToShelf`, `sample` |
| `tick` | كل دقيقة | `sample` | `checkConsistency` |
| Cashiers slider | لما تحركه | `setCashierCount` | `stats().setCashiers` |
| Speed slider / StartupCode | | `setSpeed` | |
| زرار Reset | لما تدوس | `resetSimulation` | |
| الـ experiments | بعد كل run | `resultValues` | |

---

<a id="part10"></a>

# Part 10 — إزاي تقدم المشروع

## 10.1 قبل المناقشة

- [ ] افتح المشروع وشغّله مرة على الجهاز اللي هتعرض منه.
- [ ] شغّل `ScenarioComparison` قبلها وسيب الشاشة مفتوحة أو خلي الصورة جاهزة.
- [ ] اتمرن على الـ demo مرتين.
- [ ] ذاكر Part 8 و Part 11.
- [ ] اعرف إن ملف الـ `.alp` متولّد بسكريبت Python، وكن جاهز تقول ده بصراحة لو اتسألت (سؤال 30).
- [ ] راجع قواعد كليتك بخصوص استخدام أدوات AI، وافصح عنها لو المطلوب كده.

## 10.2 خطة العرض (حوالي 8 دقايق)

| # | الجزء | الوقت | على الشاشة |
|---|---|---|---|
| 1 | Introduction | 0:30 | Store view |
| 2 | Problem statement | 0:45 | Store view |
| 3 | Objectives | 0:30 | |
| 4 | Methodology | 1:00 | |
| 5 | Architecture & workflow | 1:30 | Process logic |
| 6 | Live demo | 1:30 | Store view |
| 7 | Dashboard | 1:00 | Dashboard |
| 8 | Scenarios & results | 1:00 | ScenarioComparison |
| 9 | Conclusion | 0:30 | |

## 10.3 الـ Script (احفظه)

<div dir="ltr">

**1. Introduction**

> Good morning, doctor. My project is called Smart Supermarket Simulation System. I built it with AnyLogic. It simulates one full working day, twelve hours, in a supermarket.

**2. Problem statement**

> A supermarket has a problem. If there are few cashiers, customers wait in a long queue. If there are many cashiers, some of them have nothing to do, and this costs money. The question is: how many cashiers do we need for each level of demand?

**3. Objectives**

> My objectives are: to model the customer journey, to measure waiting time, queue length and cashier utilization, to compare different scenarios, and to check that the model works correctly.

**4. Methodology**

> I used discrete event simulation with the Process Modeling Library. Each customer is an agent. Customers arrive randomly, with an exponential time between arrivals. Shopping time follows a triangular distribution with a mean of twelve minutes. The average checkout time is three minutes. These values are assumptions, not data from a real store. I ran each scenario ten times with different random seeds and took the average.

**5. Architecture and workflow**

> This is the flowchart. The Source block creates customers. The first Delay block is shopping. The Seize block holds the checkout queue and gives the customer a free cashier from the Resource Pool. The second Delay is the checkout service. The Release block frees the cashier. A short Delay is the walk to the door, and the Sink removes the customer. The calculations are in a separate Java class called StoreStats, so I could test them alone.

**6. Live demo**

> Here is the store. Each figure is one customer. The colour shows the first section he or she visits. A green counter is free, a red counter is busy, and a grey counter is closed. Now I will increase the arrivals. You can see the queue growing. Now I will open more cashiers, and the queue becomes shorter.

**7. Dashboard**

> The dashboard shows the main indicators: total customers, average waiting time, maximum queue length, cashier utilization and customers served. The charts show arrivals, queue length, utilization for each cashier, waiting time and throughput. All values come from the running simulation.

**8. Scenarios and results**

> I compared six scenarios. With three cashiers and thirty customers per hour, the average wait is only 0.22 minutes. At fifty customers per hour it is 1.61 minutes. At seventy five customers per hour it becomes 65 minutes, because the demand is higher than the capacity. With five cashiers at seventy five per hour, the wait drops to 0.50 minutes.

**9. Conclusion**

> The number of cashiers should follow the demand. Three cashiers are enough for a normal day. Five cashiers are needed in high demand. In the future, I would use real store data, test four cashiers, and let the arrival rate change during the day. Thank you. I am ready for your questions.

</div>

## 10.4 خطوات الـ Demo

| الخطوة | تعمل إيه | تقول إيه |
|---|---|---|
| 1 | شغّل `Simulation` | "Here is the store." |
| 2 | Speed حوالي 20 | |
| 3 | Arrivals حوالي 90 | "The queue is growing." |
| 4 | استنى الطابور يبان (ياخد وقت لأن الزباين بتتسوق الأول) | اشرح الألوان |
| 5 | Cashiers = 6 | "The queue becomes shorter." |
| 6 | دوس Dashboard | اشرح الكروت |
| 7 | لو حصلت مشكلة: دوس Reset أو اعرض صور فولدر `screenshots/` | |

---

<a id="part11"></a>

# Part 11 — أسئلة الدكتور وإجاباتها

الإجابة بالإنجليزي تقولها، والعربي عشان تفهمها.

## أسئلة أساسية

<div class="qa">

<div dir="ltr">

**Q1. What is simulation?**

It is building a computer model of a real system and running it to study its behaviour.

</div>

> نموذج على الكمبيوتر لنظام حقيقي بنشغله وندرسه.

</div>

<div class="qa">

<div dir="ltr">

**Q2. Why use simulation instead of trying it in a real store?**

It is cheaper, faster and safer, and we can compare options with the same customers.

</div>

> مش هنعيّن ناس عشان نجرب، وكمان المقارنة بتبقى عادلة.

</div>

<div class="qa">

<div dir="ltr">

**Q3. Why did you choose AnyLogic?**

It supports discrete event and agent based modeling together, has ready process blocks, 2D animation, charts and experiments, and has a free learning edition.

</div>

> فيه كل اللي محتاجينه في برنامج واحد.

</div>

<div class="qa">

<div dir="ltr">

**Q4. What is a model?**

A simplified version of reality that keeps only what matters for the question.

</div>

> تبسيط للواقع فيه المهم بس.

</div>

<div class="qa">

<div dir="ltr">

**Q5. What is the problem your project solves?**

Finding a suitable number of cashiers for different levels of customer demand.

</div>

> كام كاشير محتاجين.

</div>

<div class="qa">

<div dir="ltr">

**Q6. What is an Agent?**

An object with its own data and behaviour. In my model each customer is an agent.

</div>

> كائن ليه صفات وسلوك.

</div>

<div class="qa">

<div dir="ltr">

**Q7. Which agent types do you have?**

Two: Main, which is the store, and Customer.

</div>

> المحل والزبون.

</div>

<div class="qa">

<div dir="ltr">

**Q8. What is model time?**

The time inside the simulation. My unit is the minute, and one run is 720 minutes.

</div>

> وقت المحل، مش وقتك.

</div>

<div class="qa">

<div dir="ltr">

**Q9. What is a KPI?**

A key performance indicator, a number that shows how well the system works.

</div>

> رقم بيقيس الأداء.

</div>

<div class="qa">

<div dir="ltr">

**Q10. Why did you use a Queue?**

Because cashiers are limited, so customers must wait in order. In my model it is the built-in queue of the Seize block.

</div>

> الطابور جوه بلوك Seize، مفيش بلوك Queue منفصل.

</div>

<div class="qa">

<div dir="ltr">

**Q11. What is the difference between Seize and Release?**

Seize takes a cashier from the pool, waiting if none is free. Release returns the cashier.

</div>

> واحد بيحجز والتاني بيسيب.

</div>

<div class="qa">

<div dir="ltr">

**Q12. What does the Delay block do?**

It holds the agent for a period of time. I use it for shopping, checkout and walking out.

</div>

> 3 مرات.

</div>

## أسئلة متوسطة

<div class="qa">

<div dir="ltr">

**Q13. How do you calculate waiting time?**

Checkout start time minus the time the customer joined the queue.

</div>

> `time() - queueEntryTime` في `startCheckout`.

</div>

<div class="qa">

<div dir="ltr">

**Q14. How do you calculate total time in store?**

Exit time minus arrival time.

</div>

> في `customerLeaves`.

</div>

<div class="qa">

<div dir="ltr">

**Q15. What is cashier utilization?**

Busy time divided by open time, times one hundred.

</div>

> نسبة الوقت اللي الكاشير فيه شغال.

</div>

<div class="qa">

<div dir="ltr">

**Q16. Why does waiting time increase with more customers?**

Cashiers become busy more of the time, so they cannot absorb random bursts. If demand is higher than capacity, the queue keeps growing.

</div>

> مفيش وقت فاضي يمتص الزحمة.

</div>

<div class="qa">

<div dir="ltr">

**Q17. Is 100% utilization a good target?**

No. With random arrivals, utilization near 100% means very long queues, as in scenario S4.

</div>

> S4 كان 98% والانتظار 65 دقيقة.

</div>

<div class="qa">

<div dir="ltr">

**Q18. Which distribution do you use for arrivals, and why?**

Exponential time between arrivals, which is the usual assumption when customers arrive independently of each other.

</div>

> ده افتراض شائع للوصول العشوائي المستقل.

</div>

<div class="qa">

<div dir="ltr">

**Q19. Why triangular for shopping time?**

It needs only a minimum, a most likely value and a maximum, which is useful when we have no real data.

</div>

> مناسب لما مفيش بيانات.

</div>

<div class="qa">

<div dir="ltr">

**Q20. What is a random seed?**

The starting value of the random number generator. The same seed gives the same run.

</div>

> عشان النتائج تتكرر.

</div>

<div class="qa">

<div dir="ltr">

**Q21. Why did you run ten replications?**

One run may be unusual by chance. The mean of ten runs is more reliable.

</div>

> يوم واحد ممكن يكون صدفة.

</div>

<div class="qa">

<div dir="ltr">

**Q22. What is common random numbers?**

All scenarios receive the same customers for the same seed, so differences come from the change we made.

</div>

> مقارنة عادلة.

</div>

<div class="qa">

<div dir="ltr">

**Q23. What are the model assumptions?**

One shared first come first served queue, no customer leaves the queue, a constant arrival rate, no cashier breaks, and assumed time distributions.

</div>

> راجع 8.6.

</div>

<div class="qa">

<div dir="ltr">

**Q24. Why does C1 have the highest utilization?**

A customer always takes the lowest numbered free cashier.

</div>

> ده اختيار في الكود.

</div>

<div class="qa">

<div dir="ltr">

**Q25. Why is the maximum queue 4 but the average wait only 0.17 minutes?**

The long queue happened rarely and briefly. Most customers found a free cashier.

</div>

> الأقصى لحظة، والمتوسط للكل.

</div>

<div class="qa">

<div dir="ltr">

**Q26. What happens if you close a cashier who is serving someone?**

The cashier finishes the current customer first.

</div>

> مفيش زبون بيتساب في النص.

</div>

## أسئلة تقنية

<div class="qa">

<div dir="ltr">

**Q27. How did you verify the model?**

Unit tests for the Java classes, ten checks in a validation experiment, and a consistency check every simulated minute.

</div>

> 29 اختبار + 10 فحوصات + فحص كل دقيقة.

</div>

<div class="qa">

<div dir="ltr">

**Q28. Did you validate it against a real store?**

No. I have no real data, so the numbers are results for my assumptions only.

</div>

> قول الحقيقة، دي نقطة قوة.

</div>

<div class="qa">

<div dir="ltr">

**Q29. Where is the statistics logic?**

In a plain Java class called StoreStats, separated from the animation.

</div>

> فصل الحسابات عن الرسم.

</div>

<div class="qa">

<div dir="ltr">

**Q30. Did you build the model by drag and drop?**

No. The AnyLogic project file is generated by a Python script from the layout and the Java classes. It opens and runs in AnyLogic like any model.

</div>

> اعترف بيها بوضوح، وافهم `tools/generate_model.py` بشكل عام.

</div>

<div class="qa">

<div dir="ltr">

**Q31. Why is utilization time weighted?**

Because what matters is how long a cashier was busy, not how many times it became busy.

</div>

> بنحسب بالزمن.

</div>

<div class="qa">

<div dir="ltr">

**Q32. What does `(Customer) agent` mean?**

It is a Java cast. The block gives a general agent and we treat it as a Customer.

</div>

> عشان نقرأ صفاته.

</div>

<div class="qa">

<div dir="ltr">

**Q33. How are the charts updated?**

A cyclic event runs every quarter minute. Once per simulated minute it adds a point to each DataSet, and the plots draw these DataSets.

</div>

> `animationTick` ← `tick` ← `sample`.

</div>

<div class="qa">

<div dir="ltr">

**Q34. What is a Parameter Variation experiment?**

It runs the same model many times with different parameter values.

</div>

> 60 run في المقارنة.

</div>

<div class="qa">

<div dir="ltr">

**Q35. How do you avoid division by zero?**

A helper method called ratio returns zero when the denominator is zero.

</div>

> اختبار zero demand بيتأكد.

</div>

<div class="qa">

<div dir="ltr">

**Q36. What is the capacity of three cashiers?**

About sixty customers per hour, because the average checkout is three minutes.

</div>

> `3 x 60 / 3 = 60`. وفي S4 الـ throughput طلع حوالي 59.

</div>

<div class="qa">

<div dir="ltr">

**Q37. What are the limitations?**

Assumed data, one queue, straight line movement, no customer abandonment, constant arrival rate, and only three and five cashiers compared.

</div>

> كن صريح.

</div>

<div class="qa">

<div dir="ltr">

**Q38. How would you improve the project?**

Use real data, add a demand profile during the day, test four cashiers, add self checkout and optimize cost against waiting time.

</div>

> Future work.

</div>

---

<a id="part12"></a>

# Part 12 — القاموس (Glossary)

| Term | الشرح |
|---|---|
| Simulation | محاكاة نظام حقيقي على الكمبيوتر |
| Model | نسخة مبسطة من الواقع |
| System | مجموعة أجزاء بتشتغل مع بعض (المحل) |
| AnyLogic | برنامج المحاكاة المستخدم |
| PLE | Personal Learning Edition النسخة المجانية للتعلم |
| Discrete Event Simulation | محاكاة بتقفز من حدث للتاني |
| Agent-Based Modeling | كل عنصر كائن مستقل |
| System Dynamics | محاكاة بالتدفقات والخزانات (مش عندنا) |
| Agent | كائن له صفات وسلوك |
| Main | الـ agent الرئيسي (المحل) |
| Customer | agent الزبون |
| Population | مجموعة agents من نوع واحد |
| Process Modeling Library (PML) | مكتبة بلوكات العمليات |
| Block | محطة في الـ flowchart |
| Port | مدخل أو مخرج البلوك |
| Connector | الخط بين بلوكين |
| Source | بلوك بيخلق agents |
| Queue | طابور انتظار |
| Seize | حجز resource |
| Delay | تأخير مدة زمنية |
| Release | تحرير resource |
| Sink | خروج الـ agent من الـ model |
| Resource | حاجة محدودة بتتحجز (كاشير) |
| ResourcePool | مجموعة resources |
| Capacity | أقصى عدد |
| Flowchart | رسم الخطوات |
| Parameter | إعداد بيتحدد من بره |
| Variable | قيمة بتتغير أثناء التشغيل |
| Constant | قيمة ثابتة |
| Function / Method | مجموعة أوامر ليها اسم |
| Argument | القيمة اللي بتدخلها للـ method |
| Return value | القيمة اللي بترجع |
| Class | قالب للكائنات |
| Object | نسخة من class |
| Array | قايمة قيم مترقمة |
| ArrayList | قايمة حجمها بيتغير |
| Casting | تحديد نوع كائن عام |
| Static | تابع للـ class مش للكائن |
| Thread | مسار تنفيذ منفصل |
| Build | تحويل الـ model لكود قابل للتشغيل |
| Event | حاجة بتحصل في وقت معين |
| Cyclic event | حدث متكرر |
| Model time | وقت المحاكاة |
| Real time | الوقت الحقيقي |
| Virtual time mode | تشغيل بأقصى سرعة |
| Run | تشغيلة واحدة |
| Replication | تكرار نفس السيناريو بـ seed تاني |
| Random seed | بداية الأرقام العشوائية |
| Common Random Numbers | نفس العشوائية لكل السيناريوهات |
| Distribution | شكل احتمالات القيم العشوائية |
| Exponential distribution | للزمن بين الوصولات |
| Poisson distribution | لعدد أحداث أو حاجات |
| Triangular distribution | أقل، أشيع، أقصى |
| Mean / Average | المتوسط |
| Confidence interval | مدى متوقع للمتوسط الحقيقي للـ model |
| Experiment | طريقة تشغيل الـ model |
| Parameter Variation | تشغيل متكرر بقيم مختلفة |
| Scenario | حالة معينة للمقارنة |
| Presentation | العناصر المرئية |
| View Area | شاشة محددة تنتقل لها |
| Animation | الحركة على الشاشة |
| Dashboard | لوحة المؤشرات |
| KPI | مؤشر أداء رئيسي |
| DataSet | نقط (وقت، قيمة) للرسم |
| Time plot | رسم قيمة عبر الزمن |
| Bar chart | رسم أعمدة |
| Slider | شريط تغيير قيمة |
| FIFO | الأول وصولا أول خدمة |
| Interarrival time | الزمن بين زبون والتاني |
| Arrival rate | عدد الوصول في الساعة |
| Service time | مدة الخدمة |
| Waiting time | مدة الانتظار |
| Throughput | الإنتاجية: عدد الخالصين في الساعة |
| Utilization | نسبة الانشغال |
| Offered load | حجم الشغل المطلوب |
| Bottleneck | عنق الزجاجة: النقطة اللي بتعطل |
| Queueing Theory | علم دراسة الطوابير رياضيا |
| Verification | هل الـ model معمول صح؟ |
| Validation | هل الـ model مطابق للواقع؟ |
| Unit test | اختبار لجزء صغير من الكود |
| Assumption | افتراض |
| Limitation | قيد أو نقص |
| CSV | ملف جدول نصي يفتح بـ Excel |

</div>
