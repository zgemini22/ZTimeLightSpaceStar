# -*- coding: utf-8 -*-
"""2. Learn."""

PAGES = {

"learn": {
    "lede": {
        "en": "The subjects I keep going back to, and the shape of what I've "
              "understood so far.",
        "zh": "我不断回头去看的那些学科，以及我目前理解到的形状。",
    },
    "body": {
        "en": """
<p>These are not tutorials. They are the notes of someone trying to hold a
subject clearly enough to explain it, which is the only reliable test of
whether you understand something at all.</p>

<p>The thread running through all of them: prefer the small number of ideas
that generate the rest. Relativity is two postulates. Computing is a handful of
abstractions repeated at every scale. Most of the useful psychology is a short
list of predictable errors. Learn the generators, and the surface details stop
needing to be memorised.</p>
""",
        "zh": """
<p>这些不是教程，而是一个人试图把某个学科端得足够清楚、以便能讲出来时留下的
笔记——而「能讲出来」是判断你是否真的懂了的唯一可靠测试。</p>

<p>贯穿其中的线索是：优先掌握那少数几个能生成其余一切的想法。相对论是
两条假设。计算是一小把在每个尺度上重复出现的抽象。有用的心理学，
大部分是一份可预测错误的短清单。掌握生成器，表层的细节就不再需要背了。</p>
""",
    },
},

"learn/physics": {
    "lede": {
        "en": "Relativity: the relations between time, light, and space — and why "
              "they were never three separate things.",
        "zh": "相对论：时间、光与空间之间的关系——以及它们为何从来就不是三样东西。",
    },
    "body": {
        "en": """
<p>This site is named after the result, so it should probably explain it.</p>

<h2>Two postulates, and everything follows</h2>
<p>Special relativity (1905) rests on two statements:</p>
<ol>
  <li>The laws of physics are the same in every inertial frame — there is no
      experiment that reveals an absolute state of rest.</li>
  <li>The speed of light in vacuum, <em>c</em>, is the same for every observer,
      regardless of how the source or the observer is moving.</li>
</ol>

<p>The first is old and uncontroversial. The second is the one that breaks
intuition. If I chase a light beam at 99% of <em>c</em>, I do not measure it
receding at 1% of <em>c</em>. I measure <em>c</em> — exactly what I would have
measured standing still.</p>

<h2>Why that costs you absolute time</h2>
<p>Speed is distance over time. If everyone measures the same speed for light
while moving differently relative to each other, then distance and time cannot
be the same for everyone. Something has to give, and what gives is the
assumption nobody had thought to question: that "now" is a fact about the
universe rather than a fact about an observer.</p>

<p>Three consequences, all measured, all routine engineering today:</p>
<ul>
  <li><strong>Time dilation.</strong> A moving clock ticks slow, by a factor
      of γ = 1 / √(1 − v²/c²). Muons created in the upper atmosphere reach the
      ground when their lifetime says they shouldn't; GPS satellites need this
      corrected continuously or positions drift kilometres per day.</li>
  <li><strong>Length contraction.</strong> The same object is shorter along
      its direction of motion, by the same γ.</li>
  <li><strong>Relativity of simultaneity.</strong> Two events that are
      simultaneous for me are not simultaneous for you if you are moving
      relative to me. This one is the deepest, and it is the one people skip
      past.</li>
</ul>

<h2>Spacetime: what is actually invariant</h2>
<p>Minkowski's reframing in 1908 is where it becomes beautiful rather than
merely strange. Time and space are not independent — they are coordinates on
one four-dimensional structure, and different observers slice it differently,
the way two people can cut the same loaf at different angles.</p>

<p>What everyone <em>does</em> agree on is the spacetime interval:</p>
<p style="font-family:var(--mono);font-size:0.95em">
s² = (ct)² − x² − y² − z²</p>
<p>That minus sign is the entire geometry of the universe in one character.
It is why light — for which s² = 0 — sits at the boundary between "before and
after" and "elsewhere," and why nothing carrying information crosses it.
Time, light, and space are one object; <em>c</em> is just the conversion factor
between the units we happened to invent for two of them.</p>

<h2>General relativity, in one line</h2>
<p>Ten years later Einstein extended it to gravity, and the sentence that
carries the idea is Wheeler's: <em>spacetime tells matter how to move; matter
tells spacetime how to curve.</em> Gravity is not a force pulling you down. You
are moving in a straight line — through a geometry that isn't flat. Clocks run
slower deeper in a gravitational well; that effect is also in your phone's GPS
fix, and it is larger than the velocity effect and points the other way.</p>

<h2>Why I keep coming back to it</h2>
<p>Because it is the clearest case in all of science of an intuition being
wrong not through lack of data but through an unexamined assumption. Nobody had
evidence that time was universal. They had never thought to ask. That failure
mode is not confined to physics.</p>
""",
        "zh": """
<p>这个网站是以这个结果命名的，那大概应该把它讲清楚。</p>

<h2>两条假设，其余一切由此而来</h2>
<p>狭义相对论（1905）建立在两句话之上：</p>
<ol>
  <li>物理定律在每一个惯性参考系中都相同——没有任何实验能揭示出
      绝对静止的状态。</li>
  <li>真空中的光速 <em>c</em> 对每一个观察者都相同，与光源或观察者
      如何运动无关。</li>
</ol>

<p>第一条古老且无争议。第二条才是击穿直觉的那条。如果我以 99% 的
<em>c</em> 去追一束光，我并不会测到它以 1% 的 <em>c</em> 离我而去。
我测到的是 <em>c</em>——和我站着不动时测到的完全一样。</p>

<h2>为什么这要以「绝对时间」为代价</h2>
<p>速度是距离除以时间。如果所有人在彼此不同的运动状态下都测到相同的光速，
那么距离和时间就不可能对所有人都相同。总得有东西让步，而让步的，
是那个从没有人想到要质疑的假设：「现在」是关于宇宙的事实，
而不是关于某个观察者的事实。</p>

<p>三个推论，都被测量过，今天都是常规工程：</p>
<ul>
  <li><strong>时间膨胀。</strong>运动的钟走得慢，因子为
      γ = 1 / √(1 − v²/c²)。高空产生的 μ 子按其寿命本不该抵达地面，
      却抵达了；GPS 卫星需要持续修正这一项，否则定位每天漂移数公里。</li>
  <li><strong>长度收缩。</strong>同一个物体沿运动方向变短，
      因子同样是 γ。</li>
  <li><strong>同时性的相对性。</strong>对我而言同时发生的两个事件，
      对相对我运动的你而言并不同时。这一条最深，也最常被人略过。</li>
</ul>

<h2>时空：真正不变的是什么</h2>
<p>闵可夫斯基在 1908 年的重新表述，使它从「奇怪」变成「优美」。
时间与空间并非彼此独立——它们是同一个四维结构上的坐标，
不同的观察者以不同的方式切开它，就像两个人可以用不同的角度切开同一条面包。</p>

<p>所有人<em>确实</em>都同意的，是时空间隔：</p>
<p style="font-family:var(--mono);font-size:0.95em">
s² = (ct)² − x² − y² − z²</p>
<p>那个减号，就是整个宇宙的几何浓缩成的一个字符。它解释了为什么光——
对光而言 s² = 0——恰好位于「之前与之后」和「别处」的分界上，
以及为什么没有携带信息的东西能越过它。时间、光与空间是同一个对象；
<em>c</em> 只不过是我们碰巧为其中两者发明的单位之间的换算系数。</p>

<h2>广义相对论，一句话</h2>
<p>十年后爱因斯坦把它推广到引力，而承载这个想法的句子是惠勒的：
<em>时空告诉物质如何运动；物质告诉时空如何弯曲。</em>
引力不是把你往下拽的力。你正沿直线运动——只是在一个并不平坦的几何里。
在引力井更深处，钟走得更慢；这个效应同样在你手机的 GPS 定位里，
而且它比速度效应更大，方向相反。</p>

<h2>我为什么一再回到它</h2>
<p>因为它是整个科学中最清楚的一个例子：一种直觉之所以错，不是因为缺数据，
而是因为一个从未被检视的假设。没有人有证据表明时间是普适的，
他们只是从没想过要问。这种失效模式，并不只出现在物理学里。</p>
""",
    },
},

"learn/computer-fundamentals": {
    "lede": {
        "en": "The small set of ideas underneath everything else in the field.",
        "zh": "这个领域里其余一切之下的那一小组想法。",
    },
    "body": {
        "en": """
<p>Frameworks turn over every few years; the layer underneath them has barely
moved since the 1970s. Time spent there compounds, and time spent on the
surface mostly doesn't.</p>

<h2>The layers worth actually knowing</h2>

<h3>Machine and memory</h3>
<p>What a CPU does per cycle, what a cache line is, why sequential access can
be an order of magnitude faster than random access over the same data. Almost
every performance surprise I have ever debugged came down to the memory
hierarchy, not to algorithmic complexity.</p>

<h3>Operating system</h3>
<p>Processes and threads, virtual memory, the system-call boundary, scheduling,
file descriptors. You do not need to write a kernel; you need to know what your
program is actually asking the kernel to do, because that is where the latency
lives.</p>

<h3>Networking</h3>
<p>The layered model, TCP's guarantees and their cost, what a TLS handshake
actually exchanges, why DNS is a caching problem in disguise. Distributed
systems bugs are usually networking facts you assumed away.</p>

<h3>Data structures and complexity</h3>
<p>Not for interviews — for choosing. Knowing when a hash map's constant factor
beats a tree's better asymptotics on your actual input sizes is the entire
practical content of the subject.</p>

<h3>Concurrency</h3>
<p>Race conditions, locks and their costs, the memory model, why "it works on
my machine" and "it is correct" are unrelated claims. This is the area where
intuition is least reliable and the cost of being casually wrong is highest.</p>

<h3>Compilers and interpreters</h3>
<p>Lexing, parsing, intermediate representations, what an optimiser is and is
not allowed to do. Understanding this changes how you read your own code — you
stop writing things the compiler was going to do for you anyway.</p>

<h2>The one idea underneath all of it</h2>
<p><strong>Abstraction with a stated contract.</strong> Every layer promises
something and hides the rest. Good engineering is knowing precisely what your
layer promises — and knowing that every abstraction leaks somewhere, so the
layer below is never truly optional knowledge. That principle is the whole
field, repeated at a dozen scales.</p>
""",
        "zh": """
<p>框架每几年就换一茬；它们底下那一层从 1970 年代起几乎没动过。
花在那一层上的时间会复利，花在表层的大多不会。</p>

<h2>真正值得懂的那几层</h2>

<h3>机器与内存</h3>
<p>CPU 每个周期在做什么、什么是缓存行、为什么对同一份数据顺序访问
可以比随机访问快一个数量级。我调过的几乎每一次性能上的意外，
最后都归结到内存层次结构，而不是算法复杂度。</p>

<h3>操作系统</h3>
<p>进程与线程、虚拟内存、系统调用边界、调度、文件描述符。你不需要写内核；
你需要知道你的程序实际在请内核做什么，因为延迟就住在那里。</p>

<h3>网络</h3>
<p>分层模型、TCP 的保证及其代价、一次 TLS 握手到底交换了什么、
为什么 DNS 本质上是一个伪装成别的东西的缓存问题。
分布式系统的 bug，通常是你想当然略过的网络事实。</p>

<h3>数据结构与复杂度</h3>
<p>不是为了面试，而是为了做选择。知道在你实际的输入规模上，
哈希表的常数因子何时会胜过树更好的渐进复杂度——
这就是这门学科全部的实践内容。</p>

<h3>并发</h3>
<p>竞态、锁及其代价、内存模型，以及为什么「在我机器上能跑」和「它是正确的」
是毫不相干的两个断言。这是直觉最不可靠、而随便搞错代价最高的领域。</p>

<h3>编译器与解释器</h3>
<p>词法、语法分析、中间表示，以及优化器被允许和不被允许做什么。
懂了这些会改变你读自己代码的方式——你会不再手写那些编译器本来就会替你做的
事情。</p>

<h2>这一切之下的那一个想法</h2>
<p><strong>带有明确契约的抽象。</strong>每一层承诺一些东西，隐藏其余。
好的工程，是精确地知道你这一层承诺了什么——并且知道任何抽象都会在某处泄漏，
所以下一层永远不是真正可选的知识。这条原则就是整个领域，
在十几个尺度上重复。</p>
""",
    },
},

"learn/ai": {
    "lede": {
        "en": "What the machines are actually doing, kept separate from what it "
              "feels like they're doing.",
        "zh": "这些机器实际在做什么——与它们看起来像在做什么，分开来看。",
    },
    "body": {
        "en": """
<p>I try to hold two things at once: real respect for how much these systems
can do, and an accurate mental model of the mechanism. Both slip easily.
Overestimate and you trust output you shouldn't; underestimate and you keep
doing by hand what could have been done in a minute.</p>

<h2>The mechanism, stated plainly</h2>
<p>A large language model is a function from a sequence of tokens to a
probability distribution over the next token, with hundreds of billions of
parameters fitted to make that distribution match text. The transformer's
central trick is attention: each position computes a weighted read over every
other position, so context is built by relevance rather than by proximity.
Everything else — instruction following, reasoning traces, tool use — is that
one capability, shaped by what the model was trained and post-trained on.</p>

<h2>What follows from the mechanism</h2>
<ul>
  <li><strong>Fluency is not knowledge.</strong> The same process produces a
      correct citation and a fabricated one, with identical confidence in the
      prose. Verification has to come from outside the model.</li>
  <li><strong>Context is the main lever.</strong> Most bad output is
      underspecified input. What is in the window at generation time matters
      more than almost any other variable you control.</li>
  <li><strong>Retrieval beats recall.</strong> Give the model the document.
      Don't ask it to remember the document.</li>
  <li><strong>Tools close the loop.</strong> A model that can run code, search,
      and read files can check itself. That shift — from producing text to
      taking actions with observable results — is the real change of the last
      few years.</li>
</ul>

<h2>Where the honest uncertainty is</h2>
<p>Whether scaling continues to buy general capability; how much of "reasoning"
is search over learned patterns versus something structurally new; how to
evaluate systems whose failure modes are rare and correlated. Anyone who tells
you these are settled is selling something. I'd rather hold the open questions
open than adopt a confident position I can't defend.</p>
""",
        "zh": """
<p>我试着同时端住两件事：对这些系统能力的真实尊重，以及对其机制的准确心智
模型。两者都很容易滑掉。高估了，你会信任本不该信任的输出；低估了，
你会继续手工做那些本可以一分钟完成的事。</p>

<h2>把机制直说</h2>
<p>大语言模型是一个从 token 序列到「下一个 token 的概率分布」的函数，
其中数千亿个参数被拟合，以使该分布匹配文本。Transformer 的核心技巧是注意力：
每个位置都对其他所有位置做一次加权读取，因此上下文是按相关性、
而非按邻近程度构建的。其余的一切——指令遵循、推理过程、工具使用——
都是这一项能力，被训练与后训练的内容塑造成的样子。</p>

<h2>从机制能推出什么</h2>
<ul>
  <li><strong>流畅不等于知识。</strong>同一个过程既产出正确的引用，
      也产出编造的引用，而文字里的自信程度完全一样。
      验证必须来自模型之外。</li>
  <li><strong>上下文是主要的杠杆。</strong>大多数糟糕的输出源于欠定的输入。
      生成时窗口里有什么，比你能控制的几乎任何其他变量都更重要。</li>
  <li><strong>检索胜过回忆。</strong>把文档给模型，
      而不是要求它记住那份文档。</li>
  <li><strong>工具闭合了回路。</strong>一个能运行代码、能搜索、能读文件的
      模型可以检验自己。从「产出文本」到「采取有可观察结果的行动」——
      这个转变，是过去几年真正的变化。</li>
</ul>

<h2>诚实的不确定在哪里</h2>
<p>规模化是否会继续买到通用能力；「推理」中有多少是对已学模式的搜索、
又有多少是结构上新的东西；如何评测那些失败模式罕见且相互关联的系统。
谁若告诉你这些已有定论，他多半在卖什么东西。我宁愿让开放的问题保持开放，
也不愿采取一个我辩护不了的自信立场。</p>
""",
    },
},

"learn/psychology": {
    "lede": {
        "en": "The study of predictable error — in others, and more usefully in "
              "yourself.",
        "zh": "关于可预测的错误的学问——在别人身上，更有用的是在自己身上。",
    },
    "body": {
        "en": """
<p>The reason psychology is worth an engineer's time is that it is the
debugging manual for the instrument you do all your other work with. And the
instrument has known, documented, reproducible faults.</p>

<h2>The ideas I use most</h2>
<h3>Cognitive distortions</h3>
<p>A short, finite list of ways thinking goes wrong under emotional load. Being
able to name the pattern — "that's catastrophising" — creates just enough
distance to examine the claim instead of living inside it. See
<a href="/happy/cbt/">CBT</a>.</p>

<h3>The two systems</h3>
<p>Fast, automatic, associative judgement versus slow, effortful, sequential
reasoning. The practical content: you can't stop system-one answers from
arriving, but you can build the habit of noticing when a question deserves
system two — and high stakes plus high confidence is the signal.</p>

<h3>Attachment</h3>
<p>Early relational patterns become default expectations about closeness and
distance. The value isn't the taxonomy; it's realising that your reaction to a
partner's silence is a learned prior, not a measurement of the situation.</p>

<h3>Self-worth as a stable quantity</h3>
<p>The most consequential difference I've observed between people is whether
their sense of worth is contingent on the last outcome. When it isn't,
criticism becomes information, failure becomes data, and other people's success
stops being subtraction. Nearly everything else downstream is easier.</p>

<h2>Reading it honestly</h2>
<p>A large fraction of famous social psychology results did not replicate.
Treat any single striking finding as a hypothesis. The things that survived —
the clinical CBT literature, the basic cognitive-bias work, the sleep and
exercise findings — are worth building habits on. Most of the rest is worth
knowing about and not worth reorganising your life around.</p>
""",
        "zh": """
<p>心理学值得一个工程师花时间，是因为它是你用来完成其他一切工作的那台仪器的
调试手册。而这台仪器有已知的、被记录在案的、可复现的故障。</p>

<h2>我用得最多的几个想法</h2>
<h3>认知扭曲</h3>
<p>一份简短有限的清单，列出思维在情绪负荷下出错的方式。能给模式命名——
「这是灾难化」——就制造出刚好够用的距离，让你去检视那个断言，
而不是住在它里面。见<a href="/happy/cbt/">认知行为疗法</a>。</p>

<h3>两个系统</h3>
<p>快速、自动、联想式的判断，对上缓慢、费力、序列式的推理。实践内容是：
你无法阻止系统一的答案冒出来，但你可以养成习惯，注意到某个问题值得动用
系统二——而「高风险 + 高自信」就是那个信号。</p>

<h3>依恋</h3>
<p>早期的关系模式会变成关于亲近与距离的默认预期。价值不在于那套分类，
而在于意识到：你对伴侣沉默的反应，是一个习得的先验，
而不是对当下情境的测量。</p>

<h3>把自我价值当作一个稳定的量</h3>
<p>我观察到的人与人之间最有后果的差别，是他们的价值感是否取决于最近一次
结果。当它不取决于时，批评变成信息，失败变成数据，别人的成功也不再是
对你的减法。下游几乎所有事情都会因此变得容易。</p>

<h2>诚实地读它</h2>
<p>相当大比例的著名社会心理学结果没有被复现。把任何单一的惊人发现
都当作假设来对待。那些活下来的——临床 CBT 文献、基础的认知偏差工作、
关于睡眠与运动的结论——值得据以建立习惯。其余大部分值得知道，
但不值得为之重排你的生活。</p>
""",
    },
},

"learn/psychology/three-column-notebook": {
    "lede": {
        "en": "A private, offline Android notebook for the three-column method — "
              "thought, distortion, rational response.",
        "zh": "一个私密、离线的 Android 三栏笔记本——念头、扭曲、理性回应。",
    },
    "body": {
        "en": """
<p>I built this because doing the three-column exercise on paper works and
doing it in a general-purpose notes app doesn't. The exercise has a shape —
three columns, a fixed list of ten distortions, a belief rating before and
after — and an app that knows that shape removes every bit of friction between
noticing a thought and writing it down.</p>

<p>The whole thing is styled like a physical notebook: cream paper, a single
margin rule, serif type on every screen. It is offline by construction. There
is no account, no sync, no network permission being used — records live in a
local database on your device and leave only if you export them yourself.</p>

<h2>What's in it</h2>
<ul>
  <li><strong>Thought records</strong> — automatic thought → distortion(s) →
      rational response, with before/after belief-strength sliders (0–100%) and
      an optional note about the situation. All ten of Burns' distortions are
      tappable chips with short descriptions.</li>
  <li><strong>Journal</strong> — a single-topic notebook on one question:
      <em>why is living in fear of opposition and criticism irrational and
      unnecessary?</em> Add a dated page whenever a fresh thought about it
      arrives.</li>
  <li><strong>English / 简体中文</strong> — every string localised, with an
      in-app language override independent of the system setting.</li>
  <li><strong>Light / dark / system theme.</strong></li>
  <li><strong>Export, import, batch add</strong> — everything goes in and out
      as a plain <code>.json</code> file whose format is documented in the app
      itself.</li>
</ul>

<h2>Built with</h2>
<p>Kotlin, Jetpack Compose (Material 3), Navigation Compose, Room for local
persistence, one ViewModel per feature over a small repository. Minimum
Android 8.0 (API 26).</p>

<div class="note">
<p><strong>Not medical software.</strong> This is an independent, unofficial
tool. It is not affiliated with or endorsed by the author or publisher of
<em>Feeling Good</em>, and it is not a substitute for professional care.</p>
</div>
""",
        "zh": """
<p>我写这个应用，是因为在纸上做三栏练习有效，而在通用笔记应用里做无效。
这个练习有它的形状——三栏、固定的十种扭曲、事前与事后的相信程度——
一个知道这个形状的应用，能把「注意到一个念头」和「把它写下来」之间的
所有摩擦都去掉。</p>

<p>整个应用被做成一本实体笔记本的样子：米白纸面、一道页边竖线、
每个界面都用衬线字体。它在设计上就是离线的：没有账号、没有同步、
不使用网络权限——记录存在你设备本地的数据库里，
只有你自己导出时才会离开。</p>

<h2>里面有什么</h2>
<ul>
  <li><strong>思维记录</strong>——自动思维 → 认知扭曲 → 理性回应，
      带事前/事后相信程度滑块（0–100%）和可选的情境说明。
      Burns 的十种扭曲都是可点选的标签，各带简短说明。</li>
  <li><strong>日志</strong>——围绕单一主题的笔记本：
      <em>为什么活在对反对与批评的恐惧中是不理性也不必要的？</em>
      每当有新的想法出现，就添加一页带日期的记录。</li>
  <li><strong>English / 简体中文</strong>——所有文案均已本地化，
      并可在应用内独立于系统设置覆盖显示语言。</li>
  <li><strong>浅色 / 深色 / 跟随系统主题。</strong></li>
  <li><strong>导出、导入、批量添加</strong>——全部数据以纯
      <code>.json</code> 文件进出，格式在应用内有说明。</li>
</ul>

<h2>技术栈</h2>
<p>Kotlin、Jetpack Compose（Material 3）、Navigation Compose、
Room 本地持久化，每个功能一个 ViewModel，其下是一层轻薄的 repository。
最低支持 Android 8.0（API 26）。</p>

<div class="note">
<p><strong>不是医疗软件。</strong>这是一个独立的、非官方的工具，
与《伯恩斯新情绪疗法》的作者或出版方无关，也未获其认可，
且不能替代专业帮助。</p>
</div>
""",
    },
},

"learn/psychology/three-column-notebook/download": {
    "lede": {
        "en": "Latest Android build, with the checksum to verify it.",
        "zh": "最新的 Android 版本，以及用于校验的哈希值。",
    },
    "body": {"en": "", "zh": ""},   # supplied by the `download` template
},

"learn/psychology/three-column-notebook/license": {
    "lede": {
        "en": "PolyForm Noncommercial License 1.0.0. Commercial use requires the "
              "author's prior written permission.",
        "zh": "PolyForm 非商业许可协议 1.0.0。商业使用须事先取得作者的书面许可。",
    },
    "body": {"en": "", "zh": ""},   # supplied by the `license` template
},

"learn/personal-care": {
    "lede": {
        "en": "Hair, skin, teeth, dressing, body health, weight, nutrition — the "
              "maintenance layer, done once properly.",
        "zh": "头发、皮肤、牙齿、穿着、身体健康、体重、营养——把维护这一层，"
              "认真做对一次。",
    },
    "body": {
        "en": """
<p>This is an engineering problem with a well-known solution and terrible
signal-to-noise in public discussion. Almost all of the benefit comes from a
small number of boring interventions done consistently. Everything else is
marketing.</p>

<h2>Teeth</h2>
<p>The highest return per minute of anything on this page, because the damage
is cumulative and not reversible. Two minutes of brushing twice daily with
fluoride toothpaste; floss or interdental brushes once daily — brushing cleans
roughly three of the five surfaces of a tooth; a professional cleaning once or
twice a year. Don't rinse with water straight after brushing; spit and leave
the fluoride in place.</p>

<h2>Skin</h2>
<p>Three things carry essentially all of the evidence: a gentle cleanser,
a moisturiser, and daily broad-spectrum sunscreen. Sun exposure is the dominant
cause of visible skin ageing, so sunscreen is the single highest-leverage item
and it is not seasonal. Add a retinoid at night if you want to go further; add
it slowly. Ten-step routines are mostly the same three things sold four
times.</p>

<h2>Hair</h2>
<p>Wash at the frequency your scalp actually needs — that is a property of your
scalp, not a rule. Condition the lengths, not the roots. Heat and tight styling
cause most avoidable damage. Persistent shedding, sudden change, or a receding
pattern is a medical question with real treatments; the earlier it is asked the
better the options are.</p>

<h2>Dressing</h2>
<p>Fit first, then fabric, then colour — in that order, and the gap between
first and third is enormous. A cheap garment that fits reads better than an
expensive one that doesn't; a tailor is the cheapest upgrade available. Keep a
narrow palette so everything combines, choose natural fibres where they touch
you, and own fewer things in better condition. Clothes that fit well are also
just more comfortable, which is most of the point.</p>

<h2>Body health and weight</h2>
<p>Strength training two or three times a week plus daily walking covers the
large majority of the benefit: muscle mass, bone density, insulin sensitivity,
mood, and the ability to keep doing all of it at seventy. Sleep is not a
lifestyle preference — it is the input everything else depends on; protect a
consistent schedule before optimising anything else.</p>
<p>Weight follows energy balance, but the sustainable version is about
composition and habit rather than a number. Protein at every meal and enough
fibre make eating less feel like a choice rather than a fight. A slow rate of
change is not a compromise; it is the only rate that survives contact with a
normal year.</p>

<h2>Nutrition</h2>
<p>The consensus that survived every diet war is unglamorous: mostly whole
foods, plenty of vegetables and fruit, adequate protein, whole grains, nuts and
legumes, limited ultra-processed food, limited added sugar, limited alcohol,
enough water. Cooking your own food is the single most effective nutrition
intervention available, which is one more reason
<a href="/happy/cooking/">it belongs under happiness</a>.</p>

<div class="note">
<p>General information from public health guidance, not medical advice. For
anything persistent, sudden, or worrying, ask a professional who can actually
examine you.</p>
</div>
""",
        "zh": """
<p>这是一个解法早已明确、而公共讨论中信噪比极差的工程问题。几乎全部收益都来自
少数几项被持续执行的、无聊的干预。其余的是营销。</p>

<h2>牙齿</h2>
<p>本页中每分钟回报最高的一项，因为损伤是累积且不可逆的。含氟牙膏，
每天两次、每次两分钟；每天一次牙线或牙缝刷——刷牙大约只清洁到一颗牙
五个面中的三个；每年一到两次洁牙。刷完牙不要马上用水漱口，
吐掉即可，让氟留在牙面上。</p>

<h2>皮肤</h2>
<p>基本上所有证据都由三件事承担：温和的清洁、保湿，
以及每天使用广谱防晒。日晒是可见皮肤老化的主要成因，
所以防晒是杠杆最高的一项，而且它不分季节。想更进一步，
可以在夜间加入维A酸类，但要慢慢加。所谓十步护肤，
多半是同样这三件事被卖了四次。</p>

<h2>头发</h2>
<p>按你头皮实际需要的频率洗——那是你头皮的属性，不是一条规则。
护发素用在发中发尾，不用在发根。高温和过紧的造型造成了大部分本可避免的损伤。
持续掉发、突然的变化、或有规律的发际线后移，是一个有真实治疗手段的医学问题；
问得越早，可选项越好。</p>

<h2>穿着</h2>
<p>先合身，再面料，最后颜色——顺序如此，而第一项与第三项之间的差距极大。
一件合身的便宜衣服，比一件不合身的贵衣服好看；找裁缝改一改，
是最便宜的升级。保持一个窄的配色，让一切都能互相搭配；
贴身的地方选天然纤维；东西少一些，状态好一些。合身的衣服同时也更舒服，
而这才是重点的大部分。</p>

<h2>身体健康与体重</h2>
<p>每周两到三次力量训练，加上每天走路，就覆盖了绝大部分收益：肌肉量、
骨密度、胰岛素敏感性、情绪，以及七十岁时还能继续做这一切的能力。
睡眠不是一种生活风格偏好——它是其他一切所依赖的输入；
在优化任何别的东西之前，先守住一个稳定的作息。</p>
<p>体重服从能量平衡，但可持续的那个版本关乎身体成分与习惯，而不是一个数字。
每餐有蛋白质、纤维足够，会让「少吃一点」感觉像一个选择，而不是一场搏斗。
缓慢的变化速度不是妥协；它是唯一能在正常的一年里活下来的速度。</p>

<h2>营养</h2>
<p>在所有饮食论战中活下来的共识毫不炫目：以完整食物为主、足量蔬果、
足够蛋白质、全谷物、坚果与豆类，限制超加工食品、限制添加糖、限制酒精、
喝够水。自己做饭是可得的最有效的营养干预，
这也是<a href="/happy/cooking/">它属于「如何快乐」那一章</a>的又一个理由。</p>

<div class="note">
<p>以上是来自公共卫生指南的一般性信息，不构成医疗建议。任何持续的、突发的
或令你担心的情况，请咨询能够真正为你做检查的专业人士。</p>
</div>
""",
    },
},

}
