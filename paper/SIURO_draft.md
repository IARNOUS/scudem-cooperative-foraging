---
title: "Individual Incentives and Collective Food Acquisition in a Two-Forager Communication Model"
author:
  - Ibrahim Arnous
  - Nikhil Amin
  - Yaohua Zhao
date: "Author-review draft — reproducibility audit"
fontsize: 11pt
geometry: margin=1in
colorlinks: true
mainfont: Latin Modern Roman
mathfont: Latin Modern Math
linkcolor: MidnightBlue
urlcolor: MidnightBlue
linestretch: 1.08
header-includes:
  - \usepackage{microtype}
  - \usepackage{xurl}
  - \usepackage{caption}
  - \captionsetup{font=small,labelfont=bf,justification=justified,singlelinecheck=false}
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small Individual incentives in two-forager communication}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{15pt}
  - \setlength{\emergencystretch}{3em}
---

**Project advisor:** Dr. Ronald Adams

Department of Mathematics, Embry-Riddle Aeronautical University, Daytona Beach, Florida, United States

**Abstract**

Sharing information can improve access to food while increasing competition for a finite resource. We study this tension using a spatial hybrid model of two foragers whose continuous movement and consumption are coupled to discrete observations, reports, and destination choices. Motivated by spider-monkey foraging, the model distinguishes personal knowledge from received claims and permits honest reports, deceptive reports, and independent foraging. Strategies are evaluated on matched random landscapes, with cumulative intake defining individual payoffs. At the baseline horizon, switching to deception against an honest partner increased individual intake by 22.5 food units for one animal and 16.7 for the other, with paired 95% intervals above zero. Mutual deception is the unique Nash equilibrium of the estimated two-strategy mean payoff table, although one deviation contrast remains statistically unresolved. Mutual honesty has higher estimated mean intake for both animals than mutual deception, while silence produces the highest baseline pair total. A parameter study finds the largest estimated main-effect range for communication reach, with uncertainty overlapping other influential factors. Because food is finite, eventual collection totals can coincide despite different acquisition histories. The results distinguish strategic incentives from collective efficiency and show how information policies can alter competition in a spatial foraging model. They provide conditional model predictions rather than a calibrated explanation of primate behavior.

**Keywords:** social foraging; hybrid dynamical system; Nash equilibrium; communication; deception; finite resources

# 1. Introduction

Information about food can reduce search time, but receiving useful information does not guarantee an increase in total food collected by a group. If two animals respond to the same report, they may converge on a patch that neither can replenish. Travel time, depletion, and competition then determine whether the report remains useful. A communicating individual may also face a conflict between improving its partner's information and preserving its own access to food.

Spider-monkey collective foraging provides motivation for studying this conflict. Ramos-Fernandez et al. [1] examine complementary information through higher-order spatial networks. Falcón-Cortés et al. [2] investigate collective learning from individual experience and information transfer. Research on contact calls links vocal characteristics and responses to caller isolation [3]. Together, these studies motivate a model containing spatially distributed knowledge, memory, and distance-limited communication. They do not prescribe the exact coordinates, report contents, or decision rules used here.

Deception introduces an additional strategic question. Wheeler [4] describes resource-related use of false alarm calls by tufted capuchins. That evidence motivates investigating misleading signals as a hypothetical policy; it does not establish that spider monkeys deliberately exchange false food-location reports. We therefore treat our communicating animals as simplified foragers inspired by primate behavior, with no claim of species-specific calibration.

Our formulation differs from a model that directly prescribes a payoff for cooperation. Food payoffs arise from a trajectory through a shared environment: policies change messages, messages change targets, and targets change opportunities to feed. This allows spatial and temporal assumptions to affect the game rather than treating its entries as fixed biological constants. The study is a computational case analysis of this coupling, with no claim that its components are individually novel.

The model was developed in response to SCUDEM XI Problem B [5], which asks how communication, information detail, accuracy, and distance affect two-animal foraging. Our central question is whether individual incentives to communicate honestly align with collective food acquisition. We use a simulation-defined normal-form game: a strategy pair determines information policies, the spatial model produces individual intake, and average intake across worlds estimates each player's payoff. Nash equilibrium describes resistance to a unilateral strategy change [6, 7]. It does not imply collective optimality, evolutionary convergence, or biological fitness maximization.

This study contributes an explicit coupling of movement and finite-resource balances with signed information reports, followed by a comparison of individual best responses and pair outcomes. Its value lies in making the consequences of these assumptions inspectable. We examine a finite-food core model, evaluate parameter dependence, and separate resolved statistical contrasts from rankings that remain uncertain.

# 2. Model formulation

## 2.1. Spatial environment and state variables

Two animals move in a bounded square of side length $L=100$. There are $M=24$ candidate food sites with centers $p_k\in\mathbb R^2$. Six sites initially contain 60 food units each; the others are barren. Thus the initial resource stock is $F_0=360$. Each animal initially knows one different stocked site. Candidate-site locations are known, but food presence must be learned through inspection or communication. The animals have identical speed and feeding capacity. Site centers are sampled uniformly inside the square with a one-unit edge margin, rejecting overlapping inspection disks. Six candidate sites are selected uniformly without replacement to hold food. Starting positions are $((L-d_0)/2,L/2)$ and $((L+d_0)/2,L/2)$. A world seed determines the site map and initial knowledge; separate animal-specific pseudorandom streams determine report choices. The same map and streams are reused across matched treatments.

Animal $i\in\{1,2\}$ has position $x_i(t)$, a current target $z_i(t)$, and cumulative food intake $E_i(t)$. Site $k$ has stock $F_k(t)\geq0$. An indicator $b_{ik}(t)$ equals one while animal $i$ feeds at site $k$ and zero otherwise. The constraints

$$b_{ik}\in\{0,1\},\qquad \sum_{k=1}^{M}b_{ik}\leq1,\qquad n_k=\sum_{i=1}^{2}b_{ik} \tag{1}$$

prevent an animal from feeding simultaneously at multiple sites. Time, distance, and food are expressed in model units. Baseline parameters are summarized in Table 1.

Table 1. Core parameters and baseline information settings. Numerical values are scenario choices, not estimates from field data.

| Quantity | Symbol | Baseline |
|---|---|---:|
| Terrain side | $L$ | 100 |
| Candidate / productive sites | $M$ / productive count | 24 / 6 |
| Initial stock per productive site | $F_k(0)$ | 60 |
| Travel speed | $v$ | 2 |
| Feeding rate per animal | $a$ | 1 |
| Inspection radius | $\rho$ | 1 |
| Evaluation horizon | $T$ | 300 |
| Communication interval | $\Delta$ | 10 |
| Communication reach | $R$ | 60 |
| Initial separation | $d_0$ | 50 |
| Report-cell width | $w$ | 0 (exact site) |
| Received-claim lifetime | $\ell$ | 60 |
| Absence reports | — | Enabled |
| Direct positive-observation protection | — | 30 |
| Repeat-report suppression window | — | 20 |
| False-negative choice probability | — | 0.5 |

For later use, collect the continuous variables into

$$y(t)=\big(x_1(t),x_2(t),F_1(t),\ldots,F_M(t),E_1(t),E_2(t)\big). \tag{2}$$

The discrete state $q(t)$ contains movement or feeding modes, target identities, private observations, received claims, and their timestamps. For a fixed discrete state, the system follows a vector field $\dot y=f_q(y)$. At an event time, an update map changes $q$ and, where appropriate, records an observation. The hybrid notation organizes the specified rules; it is not an additional behavioral assumption or an inference that all transitions have been experimentally calibrated.

## 2.2. Continuous motion and food accounting

While traveling toward a selected site, an animal follows a constant-speed direction field:

$$\dot x_i=\begin{cases}
v\dfrac{z_i-x_i}{\|z_i-x_i\|},&\text{traveling outside the arrival radius},\\
0,&\text{feeding or waiting}.
\end{cases} \tag{3}$$

Arrival at a site occurs when $\|x_i-p_k\|\leq\rho$. Stopping at this boundary avoids evaluating the normalized direction at zero distance. A newly received report can alter the target, so the overall path is piecewise directed motion rather than a single straight trajectory.

Resource depletion and intake satisfy

$$\dot F_k=-a n_k,\qquad \dot E_i=a\sum_{k=1}^{M}b_{ik}. \tag{4}$$

These equations apply while food is available. A depletion event turns off feeding at an empty site. If both animals feed there, the combined consumption rate is $2a$ and each animal receives rate $a$. There is no dominance advantage or interference penalty beyond competition for a shared stock.

Equation (3) is a kinematic assumption, and equation (4) follows from the chosen constant feeding rate. The biological literature motivates their processes without supplying these exact equations. Adding the stock and intake equations gives

$$J(t)+\sum_{k=1}^{M}F_k(t)=F_0,\qquad J(t)=E_1(t)+E_2(t), \tag{5}$$

assuming zero initial intake. Consequently,

$$0\leq J(T)\leq\min(F_0,2aT),\qquad \lim_{T\to\infty}\frac{J(T)}{T}=0. \tag{6}$$

The final limit follows from bounded cumulative food. It does not prove that every landscape or policy eventually exhausts all sites. Eventual complete collection is a separate empirical observation in the tested worlds.

**Proposition 1 (finite-resource bound).** Suppose all stock is nonnegative, feeding stops at depletion, an animal feeds at at most one site at a time, and intake is credited at the rate removed from stock. Then equation (5) holds, and equation (6) follows for all $T\geq0$.

*Proof.* Summing equation (4) over sites and animals gives cancellation of the consumption terms. Movement and information events do not create or destroy stock or accumulated intake, so the identity also persists across events. Nonnegativity gives $J(T)\leq F_0$. The indicator constraint bounds the combined feeding rate by $2a$, hence $J(T)\leq2aT$. Finally, $0\leq J(T)/T\leq F_0/T$ for $T>0$, and the right-hand side tends to zero. $\square$

This proposition explains a limitation of the objective rather than favoring a policy. A strategy can collect the same final amount at a different speed. Define

$$B(T)=\frac{1}{TF_0}\int_0^T J(t)\,dt,\qquad
\tau_\alpha=\inf\{t:J(t)\geq\alpha F_0\},\quad 0<\alpha<1. \tag{7}$$

The first quantity lies between zero and one and rewards earlier collection; the second is a threshold time and is infinite if the target is never reached. These are useful companion definitions for a finite-resource study. The game analyzed below uses $E_i(T)$, and no unreported estimates of $B$ or $\tau_\alpha$ are inferred here.

## 2.3. Inspection, memory, and destination choice

An on-site inspection reveals whether food is present. Personal observations and social claims are kept separately. In the finite-food model, a directly observed empty site remains empty; received claims instead expire after a finite lifetime. Recent personal evidence can take precedence over an incoming report. Report expiration, protection of recent observations, and restrictions on repeated reporting are separate rules.

At a decision event, an animal prioritizes eligible sites it believes contain food and selects the nearest. If no positive site is available, it selects an eligible unknown site. In notation,

$$k_i^*\in\operatorname*{arg\,min}_{k\in\mathcal C_i(t)}\|p_k-x_i(t)\|,\qquad z_i=p_{k_i^*}. \tag{8}$$

The set $\mathcal C_i$ depends on personal observations and valid received claims. Negative claims can temporarily exclude a candidate; directly observed emptiness excludes it permanently in the finite-food model. This exploration fallback also operates under silence. Communication is therefore not the only mechanism that can bring an animal to an unknown site.

For a formal description of information, let $O_{ik}\in\{?,0,1\}$ denote an unknown, empty, or positive private observation. Represent a received claim as

$$m=(j,i,Q,\sigma,t_s,t_e),\qquad \sigma\in\{-1,+1\},\qquad t_e=t_s+\ell. \tag{9}$$

Here $j$ is the sender, $i$ the receiver, $Q$ the reported site or region, $\sigma$ the absence or presence sign, and $t_s,t_e$ the sending and expiration times. This notation distinguishes an information object from the resource itself: receipt of $m$ changes a belief used in equation (8), not $F_k$. A decision event checks whether a claim remains active. A new accepted claim replaces the previous social claim for that site. Directly observed emptiness always overrides reports; a positive private observation is protected for 30 time units. Expiration is checked at decision events, with an expiration-triggered wake-up when every candidate is excluded. Thus the nominal claim lifetime does not impose a separate interruption of every ongoing movement segment.

## 2.4. Communication and deceptive intent

Message opportunities occur at times $t_m=m\Delta$. A message can pass only when

$$\|x_1(t_m)-x_2(t_m)\|\leq R. \tag{10}$$

There is no force maintaining preferred separation and no energetic cost of calling. An exact report refers to a site. A coarse report refers to a square grid cell of width $w>0$; $w=0$ denotes exact-site reporting rather than a zero-width grid calculation.

An honest policy reports according to the sender's information. A deceptive policy attempts deception with probability $p$, either hiding known food through a negative claim or fabricating a positive claim about a site. The baseline game compares honest behavior with the fully deceptive policy; parameter experiments vary the attempt probability. When an eligible positive observation is selected, a deceptive sender issues a negative claim with probability 0.5 if absence reporting is enabled. Otherwise it fabricates a positive report about a personally uninspected site, falling back to a known empty site or any site when necessary. Eligible observations are chosen by least recent reporting time, with site-index tie-breaking and a 20-unit repeat suppression window. Honest coarse absence reports require observed emptiness at every site in the cell. The sender does not inspect hidden resource stocks to guarantee that an attempted lie is false. A fabricated claim can therefore be accidentally correct.

Realized accuracy is an output. A positive regional report is correct when at least one site in its region contains food; a negative regional report is correct when none does. Correctness is assessed at transmission. Accuracy is the proportion of correct reports among reports sent and is undefined when no report is sent. A truthful report may be stale by the time the receiver arrives. Neither honest intent nor transmission-time correctness alone measures the report's eventual benefit.

For clarity, the report-correctness statistic can be written as

$$c(m,t_s)=\begin{cases}
\mathbf 1\{\exists k\in Q:F_k(t_s)>0\},&\sigma=+1,\\
\mathbf 1\{\forall k\in Q:F_k(t_s)=0\},&\sigma=-1,
\end{cases}\qquad
A=\frac{1}{N_m}\sum_{r=1}^{N_m}c(m_r,t_{s,r}),\quad N_m>0. \tag{11}$$

An attempted-deception indicator can likewise be represented as $D_i=\mathbf1\{s_i=D\}\mathbf1\{U<p\}$, with $U$ uniform on $[0,1]$. The indicator specifies intent; equation (11) evaluates realized correctness. This separation is needed when interpreting a sweep of $p$ as a change in behavior rather than as direct control of $A$.

![Figure 1. Model structure. Information changes targets, movement changes spatial contact, and feeding changes resources and subsequent knowledge. The diagram is a schematic of the model, not a measured trajectory.](figures/01_model.png){width=6.5in}

## 2.5. Numerical integration and checks

The core implementation advances constant-rate motion and consumption between selected events. Relevant events include arrival, depletion, and scheduled communication. For a segment of duration $h$ with fixed velocity and feeding indicators,

$$x_i(t+h)=x_i(t)+u_i h,\quad F_k(t+h)=F_k(t)-a n_k h,\quad E_i(t+h)=E_i(t)+a h\sum_k b_{ik}. \tag{12}$$

The next event bounds $h$ so that stock cannot become negative and motion does not overshoot an arrival boundary. Segment-wise analytic integration is exact for these fixed rates; it does not remove the need to check event detection, simultaneous-event ordering, and information-update logic. Expiration is evaluated at decision events in the core model.

For a stationary selected target and an animal currently traveling toward it, the candidate arrival time is

$$h_{\mathrm{arr},i}=\frac{\max\{\|z_i-x_i\|-\rho,0\}}{v}. \tag{13}$$

For a nonempty patch with $n_k>0$ current feeders, its candidate depletion time is

$$h_{\mathrm{dep},k}=\frac{F_k}{a n_k}. \tag{14}$$

An inactive event contributes $+\infty$. If $h_{\mathrm{msg}}$ is the time to the next scheduled message and $h_{\mathrm{other}}$ is the earliest incidental site-entry event or waiting-agent claim-expiration wake-up, a segment ends at

$$h=\min\{T-t,h_{\mathrm{msg}},h_{\mathrm{other}},\min_i h_{\mathrm{arr},i},\min_{k:n_k>0} h_{\mathrm{dep},k}\}. \tag{15}$$

These event-time formulas apply while targets, velocities, and feeding modes remain fixed. A newly arriving feeder changes $n_k$ and requires recomputing the depletion time. A message that changes a target similarly requires a new arrival calculation. A zero-time event must update the discrete state or be removed from the active event set to avoid an infinite loop.

For simultaneous feeding over a segment ending at depletion, intake is computed from the common pre-update stock and common duration. Processing animals sequentially and allowing the first to consume a full step can introduce priority that is absent from equation (4). Likewise, reaching the site at the end of a travel interval does not entitle an animal to a full interval of feeding.

A useful analytical check places a site at $(10,0)$ with radius 1 and stock 5, and animals initially at $(0,0)$ and $(15,0)$. With $v=2$ and $a=1$, arrival times are 4.5 and 2. The second animal consumes 2.5 units alone; both then feed for 1.25 units of time. Depletion occurs at 5.75 and final intakes are 1.25 and 3.75. This benchmark checks timing and allocation in addition to equation (5). Conservation alone cannot detect an algorithm that assigns the right total food to the wrong animal or at the wrong time.

## 2.6. Time scales and the meaning of model units

The time to traverse one terrain side is $t_L=L/v=50$. The time for a lone animal to consume one initial stocked patch is $t_F=60/a=60$. At baseline, the evaluation horizon therefore spans six terrain-side travel times and five isolated patch-consumption times. These comparisons explain why travel and depletion can both influence outcomes within $T=300$.

With $\xi_i=x_i/L$, $\zeta_i=z_i/L$, $\tau=t/t_L$, $f_k=F_k/60$, and $e_i=E_i/60$, the continuous equations become

$$\frac{d\xi_i}{d\tau}=\frac{\zeta_i-\xi_i}{\|\zeta_i-\xi_i\|},\qquad
\frac{df_k}{d\tau}=-\beta n_k,\qquad
\frac{de_i}{d\tau}=\beta\sum_k b_{ik},\qquad
\beta=\frac{aL}{60v}=\frac56, \tag{16}$$

with the same mode-dependent stopping rule as equation (3). The dimensionless communication interval is $\Delta/t_L=0.2$, reach is $R/L=0.6$, and horizon is $T/t_L=6$. This rescaling is an analytical restatement of the baseline, not a new parameter experiment. It makes clear that ecological interpretation requires calibration of relative travel, feeding, and information times, not simply assigning meters to an axis.

## 2.7. Implementation sources and methodological attribution

The three governing equations arise from the team's specified kinematics and food balance. Software references informed implementation planning and later checking. HyEQ and its accompanying publication [8, 9] provide a framework for continuous flows and discrete transitions. The zebrafishForaging repository [10] offers a related spatial foraging implementation, and Corke's RandomPath example [11] illustrates waypoint-based exploration. MathWorks event-location documentation [12] provides background on detecting and responding to event surfaces.

The supplied review record also compares the Higham and Higham `fox_rabbit.m` example [13] with the model's arrival condition, and the `learn-to-forage` repository [14] with patch depletion and departure choices. These are useful comparisons, but their dynamics differ from the present model: moving-target pursuit differs from travel to a stationary food site, and stochastic encounters differ from deterministic constant-rate consumption. The appendix gives a source-to-method ledger, including additional repositories identified in the review record. Identification, inspection, adaptation, and executable dependence are different levels of use; the ledger does not infer copied functions from the existence of a link.

# 3. Experimental design and strategic analysis

## 3.1. Matched worlds and parameter experiments

The reported study contains 10,392 finite-resource simulations, including a training grid, separate validation, question-specific sweeps, and robustness experiments. The grid contains $3^5\times2=486$ settings, each evaluated on 12 training worlds. Four training-only selections maximize $J(300)$, maximize $J(300)$ subject to honest reporting, maximize $B(300)$, and minimize $\tau_{0.9}$; ties select the first grid index. Each selection and its matched silent and honest controls, plus the five baseline treatments, are evaluated on 100 fresh worlds, giving 17 validation configurations. Validation does not retune the selected settings. Controlled question sweeps use 40 matched worlds per cell; food-stock robustness uses 20, and decision-rule and report-lifetime robustness each use 30. The task files override the simulator configuration defaults: the reported baseline uses $R=60$ and $d_0=50$, whereas a no-argument configuration sets $R=100$ and $d_0=80$.

Table 2. Levels in the finite parameter grid.

| Factor | Levels |
|---|---|
| Message interval $\Delta$ | 2, 10, 30 |
| Communication reach $R$ | 25, 60, 100 |
| Initial separation $d_0$ | 20, 50, 80 |
| Report width $w$ | 0, 10, 25 |
| Deception probability $p$ | 0, 0.5, 1 |
| Absence reports | Disabled, enabled |

Within a comparison, treatments use the same world and corresponding initial conditions. The treatments are silence, HH, HD, DH, and DD, where the first letter denotes animal 1's policy. Matching isolates policy differences from differences in landscape composition. It does not imply that strategies produce the same paths or information histories.

For a world-specific comparison $d_s$, uncertainty for the mean paired difference is summarized using

$$\bar d\ \pm\ t_{0.975,N-1}\frac{s_d}{\sqrt N}. \tag{17}$$

These intervals concern variability among generated worlds, conditional on the model. They do not account for uncertainty in biological assumptions or establish a simultaneous confidence statement across all exploratory comparisons. Sensitivity intervals use 2,000 bootstrap samples of the 12 training-world indices, with NumPy generator seed 4501. Each resampled world index is shared across all parameter settings, preserving the matched design. These exploratory intervals have only 12 independent worlds and are pointwise rather than simultaneous.

## 3.2. Payoffs and best responses

For strategies $s_1,s_2\in\{H,D\}$, define

$$u_i(s_1,s_2)=\mathbb E_W[E_i(T;s_1,s_2,W)], \tag{18}$$

where $W$ denotes a random world and the horizon is $T=300$. Sample means estimate these expected payoffs. Policies are fixed over a run. Reports and destinations change within a run, but the animals do not learn or evolve their strategy labels.

Let

$$g_{1H}=u_1(D,H)-u_1(H,H),\qquad g_{1D}=u_1(D,D)-u_1(H,D), \tag{19}$$

with corresponding contrasts

$$g_{2H}=u_2(H,D)-u_2(H,H),\qquad g_{2D}=u_2(D,D)-u_2(D,H). \tag{20}$$

**Proposition 2 (strict dominance in a two-action game).** If both contrasts for each player are positive, $D$ strictly dominates $H$ and DD is the unique Nash equilibrium of that two-strategy game. *Proof.* This follows because choosing $D$ yields a larger payoff against either pure opponent strategy and hence against every mixture. In particular, if the opponent chooses $H$ with probability $q$,

$$g_i(q)=qg_{iH}+(1-q)g_{iD}. \tag{21}$$

A convex combination of two strictly positive gains is strictly positive. Consequently H cannot be a best response to any opponent mixture, and only DD can be an equilibrium. $\square$

This is an algebraic statement about a specified payoff table. Applying it to estimated means does not establish the signs of the unknown expected-payoff contrasts with certainty.

More generally, let $q_1,q_2$ be the probabilities of choosing H. For a one-time randomized selection of fixed policies, expected payoff is the bilinear extension of the four pure-profile payoffs:

$$\begin{aligned}
U_i(q_1,q_2)={}&q_1q_2u_i(H,H)+q_1(1-q_2)u_i(H,D)\\
&+(1-q_1)q_2u_i(D,H)+(1-q_1)(1-q_2)u_i(D,D).
\end{aligned} \tag{22}$$

Randomizing once between H and D is different from choosing whether to deceive at each message with probability $p$. The latter can create different trajectories and is not generally represented by a convex combination of the H and D run-level payoffs. This distinction prevents conflating the parameter grid with a mixed-strategy equilibrium analysis.

Silence is an external performance baseline, not a third action in this game. A three-action equilibrium analysis would require additional outcomes in which only one animal is silent. The silent-pair total cannot supply those missing payoffs.

The paired estimator for a deviation has the explicit form

$$\widehat g=\frac1N\sum_{s=1}^N\left[E_i(T;s_i',s_{-i},W_s)-E_i(T;s_i,s_{-i},W_s)\right]. \tag{23}$$

Its sampling variance depends on covariance between the two outcomes in the same world. Intervals should therefore be calculated from the per-world differences rather than from independent-group summaries. Matching may improve precision when this covariance is positive, but it does not remove structural uncertainty about the model. The baseline game uses 100 worlds; the smaller exploratory training sample serves a different purpose and must not be substituted for the validation sample.

## 3.3. Collective performance and sensitivity

Pair performance is $J(T)$, which need not be maximized by individual best responses. The grid search selects the setting with greatest training mean within the tested finite set. It is not a continuous global optimization or a biological optimum.

For factor $j$, the reported main-effect measure is the range of conditional mean food over its tested levels:

$$S_j=\max_u\mathbb E_{\theta_{-j},W}[J(T;u,\theta_{-j})]-\min_u\mathbb E_{\theta_{-j},W}[J(T;u,\theta_{-j})]. \tag{24}$$

Other tested levels are averaged with the study's grid weighting. This measure depends on the selected parameter ranges. It is not a variance-based Sobol index and does not itself quantify the proportion of variation caused by interactions.

# 4. Results

## 4.1. Baseline food collection

At $T=300$, silence collects approximately 317.6 food units, compared with 291.6 for HH, 298.1 for HD, 297.4 for DH, and 282.7 for DD. These are pair means under the baseline settings. Mutual deception has the smallest pair total, despite its individual strategic appeal. Mixed profiles have larger totals than HH, so mutual honesty is not the group-maximizing profile among all communicating pairs either.

![Figure 2. Baseline food collection and estimated individual payoff table at T = 300. The dashed line in (a) marks the initial stock of 360. Means and 95% t intervals are computed from the 100 validation worlds. Pair-total error bars describe each treatment mean; comparisons between treatments use paired differences. The highlighted DD cell in (b) is the equilibrium of the estimated mean table, subject to the uncertainty in Figure 3.](figures/02_payoffs.png){width=6.5in}

The individual table contains HH $(144.1,147.5)$, HD $(133.9,164.3)$, DH $(166.6,130.8)$, and DD $(141.2,141.4)$. All calculations use the unrounded per-world outputs; displayed entries are rounded only for presentation. HH exceeds DD by 2.84 food units for animal 1 (paired 95% interval $-5.10$ to $10.78$) and 6.07 for animal 2 ($-1.62$ to $13.77$). The pair difference is 8.91 ($-0.77$ to $18.59$). HH therefore Pareto-dominates DD in the estimated mean table, while the individual expected-payoff improvements remain statistically unresolved.

## 4.2. Individual incentives and the estimated equilibrium

Against an honest partner, animal 1 gains 22.5 food units by deceiving, with a paired 95% interval of 17.1–27.9. Animal 2 gains 16.7, with interval 10.9–22.6. These comparisons provide evidence of a unilateral incentive to leave HH under the baseline assumptions.

Against a deceptive partner, the gains are 7.3 for animal 1, with interval −0.7–15.4, and 10.7 for animal 2, with interval 2.2–19.1. The animal 1 contrast is unresolved at this interval level. Its interval is consistent with a modest disadvantage as well as an advantage from deception.

![Figure 3. Individual gains from changing H to D with the partner's policy held fixed. Points and paired 95% intervals are the reported baseline estimates over 100 matched worlds. The interval crossing zero prevents a conclusive positive best-response claim for animal 1 against D.](figures/03_deviations.png){width=6.5in}

All four estimated gains are positive. Equation (21), evaluated from the unrounded per-world means and shown to three decimals, becomes

$$\widehat g_1(q)\approx7.349+15.174q,\qquad \widehat g_2(q)\approx10.650+6.089q. \tag{25}$$

Both are positive for every $q\in[0,1]$. Thus $D$ is strictly dominant for both players in the estimated table, which has unique equilibrium DD and no nondegenerate mixed equilibrium. Separate rounding of the displayed payoff entries and contrasts can produce differences of 0.1; equation (25) uses the unrounded data. It is an algebraic calculation from estimated payoffs, not a confidence band over $q$.

Each player's displayed payoff ordering has the familiar temptation–reward–punishment–sucker structure: unilateral deception against H gives the largest individual payoff, HH is next, DD follows, and honesty against D gives the smallest. The mean game therefore has a prisoner's-dilemma incentive pattern, with asymmetric empirical payoffs. However, some uncertainty remains about the ordering in the underlying expected game. In particular, the HH-versus-DD intervals reported above include zero for both animals.

At the unrounded estimated means, the minimum gain from D over any opponent mixture is approximately 7.3495 for animal 1 and 10.6505 for animal 2. This gives a simple deterministic perturbation check. If every payoff entry for player $i$ were perturbed by at most $\varepsilon_i$, each deviation gain could change by at most $2\varepsilon_i$. Strict dominance would therefore be preserved whenever

$$\varepsilon_1<\frac{\widehat g_{1D}}2\approx3.6747,\qquad \varepsilon_2<\frac{\widehat g_{2D}}2\approx5.3252. \tag{26}$$

The exact thresholds are half the unrounded estimated deviation gains; the displayed decimals are approximations. These bounds follow from the estimated payoff table and are not confidence bounds on payoff estimation. In particular, the observed uncertainty in $g_{1D}$ prevents treating this deterministic robustness calculation as statistical confirmation.

The result should not be described as animals settling on or evolving toward DD. It is a static comparison of fixed policies. Nor does it establish that DD is best for the pair: its baseline pair total is approximately 8.9 units below HH and 34.9 below silence.

## 4.3. Parameter dependence

Communication reach has the largest reported range of conditional mean pair intake, 15.5 units (95% interval 8.2–22.9). Initial separation follows at 11.0 (7.5–16.2), and deception probability at 10.1 (7.7–20.1). Their overlapping intervals do not establish a definitive ordering. Interval estimates for the remaining factors are shown in Figure 4.

![Figure 4. Reported main-effect ranges over the finite parameter grid, with reported 95% intervals. The ranking is conditional on the sampled levels and the averaging definition in equation (24). Overlap among leading factors limits claims that one is universally more important.](figures/04_sensitivity.png){width=6.5in}

Controlled contrasts likewise limit strong claims about frequency and detail. For honest pairs, interval 2 versus 30 changes intake by −10.4 units (−21.6 to 0.7). Coarse reports of width 25 versus exact reports change intake by +2.8 (−5.9 to 11.5). For deceptive pairs, the corresponding width contrast is +16.2 (−0.1 to 32.5). Each interval includes zero. These trends motivate interpretation of communication costs through travel and competition, but do not resolve a universally superior interval or detail level.

In the reported accuracy sweep, realized correctness falls from approximately 1.0 to 0.12 as intended deception increases from zero to one, while pair intake remains approximately 286–292. This is an association within a policy sweep. Changing deception also changes report content and trajectories, so the experiment does not isolate a causal effect of accuracy alone.

A reach comparison reports decreases of 19.7 units for HH and 39.9 for DD when reach increases from 25 to 100. At reach 25, DD exceeds HH by 15.3 units, with interval 2.6–28.1. This illustrates how a baseline ranking can change with spatial communication conditions. Starting separation and communication reach remain distinct from an actively maintained inter-animal distance.

## 4.4. Validation and the finite horizon

The setting selected for highest training $J(300)$ has $\Delta=2$, $R=60$, $d_0=20$, $w=25$, deception probability $p=0.5$ for both animals, and absence reports enabled. It collects 307.7 units on fresh validation worlds, compared with 318.9 for matched silence. The paired difference is −11.2 (−19.9 to −2.4). At the same selected settings, it exceeds honest behavior by 15.2 (6.0–24.4). A setting can therefore improve on one communicating policy while remaining inferior to independence.

In the tested training worlds, all 486 settings collect the full resource stock by time 1500. This empirical tie is compatible with very different finite-horizon paths. Equations (5)–(6) explain why cumulative food cannot provide a permanently increasing distinction between strategies in a finite environment. They also show why long-run average intake is inappropriate as a sustained-performance measure without replenishment.

Additional assumption checks vary food per site, claim lifetime, and positive-first versus nearest-site targeting. The reported HH-minus-DD intervals all span zero in those checks. Their changing point estimates are evidence of unresolved comparisons, not established reversals of superiority.

# 5. Discussion

## 5.1. Why individual and collective outcomes can diverge

The model provides a direct route from a message to a payoff: the report changes a destination, travel changes arrival time, and arrival changes access to a depleting stock. Honest information may reduce search, but it may also bring a competitor to a resource that the sender could otherwise consume. A fabricated report can waste a partner's travel time or redirect it toward a different site. Accidental discoveries can partially offset misleading information.

These pathways make the payoff results plausible, but the reported aggregate data do not uniquely identify their relative contributions. Claims that reduced crowding or exploratory redirection causes a particular gain would require event-level measures, such as time jointly feeding, travel to depleted sites, and discoveries following reports. The present paper therefore treats these as model mechanisms consistent with the results rather than separately estimated causal effects.

The alternative targeting check is useful because the response policy mediates information value. A statement that accuracy does not automatically maximize food is conditional on that policy. Animals with a different rule for balancing private knowledge and received claims could respond differently to the same messages.

## 5.2. What the game-theoretic result means

The estimated equilibrium concerns unilateral incentives under a fixed horizon and a specified strategy set. It is distinct from maximizing $J(T)$, from assessing long-run fitness, and from determining which policies real animals adopt. The displayed mean table supports the algebraic dominance calculation, while the intervals constrain statistical generalization.

Silence deserves particular attention because it outperforms every communicating pair in the baseline sample means. However, introducing silence as an individual option would alter the game and require additional simulations. We do not infer a three-strategy equilibrium from a jointly silent control.

Similarly, population-level evolutionary stability cannot be inferred from two fixed agents. Repeated encounters could introduce contingent responses or partner switching, but neither mechanism is modeled. These distinctions preserve the usefulness of the payoff analysis without extending it beyond the experiments.

## 5.3. Biological scope and limitations

The model is motivated by primate foraging and communication studies [1, 2, 3, 4], but it simplifies behavior substantially. It assumes known candidate coordinates, identical animals, constant travel and feeding rates, a hard communication cutoff, and no energetic signaling cost. It excludes sensory detection at a distance, relationship history, reproductive consequences, and a strategy-learning process. Field observations would be needed to calibrate spatial and temporal scales and to evaluate whether the reporting abstraction captures relevant behavior.

The literature does not establish that spider monkeys intentionally fabricate food coordinates. Nor does a short-term food payoff measure survival or reproductive success. Partner relationships, seasonal conditions, and group size could alter incentives, but the present experiments do not show that any omitted factor would favor honesty.

Food renewal would create a different long-run problem by allowing intake to continue after initial stocks are exhausted. A renewable-resource extension was explored separately during the project, but its executable model and per-world outputs are outside the archived v4 analysis. We therefore exclude its numerical comparisons from this paper and make no inference that replenishment favors either strategy.

## 5.4. Reproducibility and evidential limits

The supplementary archive contains the unchanged v4 simulator, analysis drivers, all task configurations and per-world outputs, and scripts for regenerating the analyses and figures. Training comprises 5,832 runs, validation 1,700, and controlled and robustness experiments 2,860. Training seeds are 1--12 and validation seeds are 10001--10100; the question and robustness seed ranges are disjoint from both. The design generators reproduce all archived task rows and the four training-selected configurations.

All archived statistical tables were recalculated from per-world outputs. The paired payoff intervals were also recomputed independently. The simulator's tests cover deterministic replay, animal-label symmetry, food conservation, no-contact comparisons, feeding, absence reports and optimizer selection. An additional access adapter invokes the unchanged simulation routine for the analytical arrival/depletion benchmark in Section 2.5. The supplementary verification report records the fresh-run comparison, numerical tolerance and environment. MATLAB-compatible source was executed in GNU Octave 10.3.0; execution under MATLAB itself has not been tested in this audit.

# 6. Conclusion

A spatial two-forager model with finite resources produces a conflict between individual incentives and collective food acquisition. Both animals gain from deceiving an honest partner in the baseline matched-world comparisons. Mutual deception is the equilibrium of the estimated mean payoff table, yet mutual honesty improves both displayed individual means and silence gives the highest pair total. Uncertainty leaves one best-response contrast unresolved, so the expected-game equilibrium requires qualification.

Communication outcomes depend on spatial access, report handling, and the finite evaluation horizon. The study offers a transparent example of how individual incentives can differ from group performance without an explicit reward for deception. Its conclusions apply to the stated model and tested settings. Species-specific and long-term interpretations require additional evidence.

# Acknowledgments

We thank Dr. Ronald Adams for serving as faculty mentor and coach, and SCUDEM for the problem that motivated this investigation.

# Author contributions

Ibrahim Arnous led mathematical formulation and research direction; Yaohua Zhao led coding and modeling; Nikhil Amin led data analysis. The team collaborated on interpretation and presentation. These role descriptions should be confirmed by all authors before submission.

# Code, data, and preparation statement

The model was developed in MATLAB-compatible form; the documented computational execution used GNU Octave 10.3.0. Analysis and visualization used NumPy, pandas, SciPy, and Matplotlib [15, 16, 17, 18, 19]. The supplementary reproducibility package includes the final v4 source, task designs, archived and replayed per-world results, statistical analysis and figure scripts. The simulator is a single self-contained file using standard numerical functions; the cited external model repositories are implementation references rather than runtime dependencies. The source header identifies the implementation as original and AI-assisted. The source-to-method ledger records the reviewed examples without assigning them authorship of the model equations.

# Declaration of AI-assisted research and manuscript preparation

ChatGPT and Claude were used to support literature discovery, explanation and checking of equations, identification and comparison of code repositories, debugging, and interpretation of simulation summaries. AI assistance also contributed to model and code development, analysis support, and preparation of project documents. ChatGPT assisted in drafting and revising this manuscript, formatting equations, and generating figures from the team's archived numerical data. The charts in this revision use archived per-world data and explicitly identified analytical calculations. Reproducibility checks and fresh executions of the unchanged v4 model are documented in the supplementary verification report.

The authors assume responsibility for all content. This includes mathematical claims, numerical results, source attribution, and interpretation. Tool outputs are not treated as independent evidence for biological or computational claims. Verification and final disclosure details remain subject to author review before submission.

# Appendix. Source-to-method ledger

Table 3. Biological and mathematical sources, with the scope of their contribution. The sources motivate mechanisms; numerical parameters remain scenario choices.

| Source | Role in this study | Scope of attribution |
|---|---|---|
| Ramos-Fernandez et al. [1] | Complementary spatial information | Motivation for different initial knowledge; no imposed one-third overlap |
| Falcón-Cortés et al. [2] | Experience and social information | Motivation for distinct private and received information |
| Ordóñez-Gómez et al. [3] | Contact calls and isolation | Motivation for contact dependence; no fitted hard cutoff |
| Wheeler [4] | Deceptive capuchin alarm calls | Motivation for a hypothetical misleading-report policy |
| Nash [6]; Sethi and Weibull [7] | Unilateral incentives and equilibrium | Definition used for the simulation-generated payoff table |

Table 4. Implementation references. These entries separate documented review from executable dependencies.

| Resource | Relevant component | Documented status |
|---|---|---|
| HyEQ and toolbox paper [8, 9] | Continuous flows and discrete events | Reviewed implementation framework |
| zebrafishForaging [10] | Spatial foraging and food updates | Reviewed related simulation; different resource dynamics |
| RandomPath [11] | Exploration and waypoints | Reviewed example; vehicle steering is outside this model |
| MathWorks event documentation [12] | Event surfaces and integration termination | Numerical-method reference |
| fox_rabbit.m [13] | Arrival threshold and normalized direction | Compared in the supplied review record |
| learn-to-forage [14] | Patch depletion and departure decisions | Compared in the supplied review record |
| Foraging-variability [20] | Patch-choice modeling | Identified as a related resource in the review record |
| ABM [21] | Private and social cues | Identified as a related resource; no verified incorporation |
| Level-Based Foraging [22] | Multi-agent rewards and simulation structure | Identified as a related resource; no verified incorporation |
| GNU Octave [15] | Numerical execution | Documented runtime for MATLAB-compatible code |
| NumPy, SciPy, Matplotlib, pandas [16, 17, 18, 19] | Analysis and visualization | Documented computational tools |

The three resources identified only as related leads are included to preserve the supplied research record; they are not evidence for a model equation or a reused algorithm. No license or code-copy claim follows from this table. Any retained third-party source must be identified at file and revision level, with its license obligations checked independently.


# References

[1] G. Ramos-Fernandez, R. S. Walker, M. J. Silk, D. Boyer, and S. E. Smith Aguilar. Uncovering complementary information sharing in spider monkey collective foraging using higher-order spatial networks. *npj Complexity*, 3, article 1, 2026. <https://doi.org/10.1038/s44260-025-00060-0>.

[2] A. Falcón-Cortés, D. Boyer, and G. Ramos-Fernández. Collective learning from individual experiences and information transfer during group foraging. *Journal of the Royal Society Interface*, 16(151), 20180803, 2019. <https://doi.org/10.1098/rsif.2018.0803>.

[3] J. D. Ordóñez-Gómez, A. M. Santillan-Doherty, and K. Hammerschmidt. Acoustic variation of spider monkey (*Ateles geoffroyi*) contact calls is related to caller isolation and affects listeners’ responses. *PLOS ONE*, 14(4), e0213914, 2019. <https://doi.org/10.1371/journal.pone.0213914>.

[4] B. C. Wheeler. Monkeys crying wolf? Tufted capuchin monkeys use anti-predator calls to usurp resources from conspecifics. *Proceedings of the Royal Society B*, 276(1669), 3013–3018, 2009. <https://doi.org/10.1098/rspb.2009.0544>.

[5] COMAP. Problem B: Group Dynamics In Foraging. *SCUDEM XI 2026 Problems*, 2026. Official problem statement supplied to the team. <https://www.scudem.org/>.

[6] J. Nash. Non-Cooperative Games. *Annals of Mathematics*, 54(2), 286–295, 1951. <https://doi.org/10.2307/1969529>.

[7] R. Sethi and J. Weibull. What Is…Nash Equilibrium? *Notices of the American Mathematical Society*, 63(5), 526–528, 2016. <https://doi.org/10.1090/noti1375>.

[8] Hybrid Systems Laboratory. *Hybrid Equations Toolbox (HyEQ)*, release 3.0.0.76. <https://github.com/pnanez/HyEQ_Toolbox/releases/tag/3.0.0.76>.

[9] R. G. Sanfelice, D. A. Copp, and P. Ñañez. A toolbox for simulation of hybrid systems in Matlab/Simulink: Hybrid Equations (HyEQ) Toolbox. *Proceedings of the 16th International Conference on Hybrid Systems: Computation and Control*, 101–106, 2013. <https://doi.org/10.1145/2461328.2461346>.

[10] R. Harpaz and E. Schneidman. *zebrafishForaging*: code and data accompanying “Social interactions drive efficient foraging and income equality in groups of fish.” <https://github.com/schneidmanlab/zebrafishForaging>. Relevant archive: `ForagingModel.zip`.

[11] P. I. Corke. *RandomPath.m*, Robotics Toolbox for MATLAB. <https://github.com/petercorke/robotics-toolbox-matlab/blob/master/RandomPath.m>.

[12] The MathWorks, Inc. *ODE Event Location*. MATLAB documentation. <https://www.mathworks.com/help/matlab/math/ode-event-location.html>.

[13] D. J. Higham and N. J. Higham. *MATLAB Guide*, third-edition program files: `fox_rabbit.m`. <https://github.com/higham/matlab-guide-3ed/blob/master/fox_rabbit.m>.

[14] Z. P. Kilpatrick and A. El Hady. *learn-to-forage*: code for learning and decision-making in depleting and replenishing environments. <https://github.com/zpkilpat/learn-to-forage>. Relevant examples: `make_fig4.m` and `make_fig5.m`.

[15] GNU Octave. *GNU Octave*, version 10.3.0. <https://octave.org/>.

[16] C. R. Harris et al. Array programming with NumPy. *Nature*, 585, 357–362, 2020. <https://doi.org/10.1038/s41586-020-2649-2>.

[17] P. Virtanen et al. SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272, 2020. <https://doi.org/10.1038/s41592-019-0686-2>.

[18] J. D. Hunter. Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95, 2007. <https://doi.org/10.1109/MCSE.2007.55>.

[19] The pandas development team. *pandas*. <https://pandas.pydata.org/>.

[20] Humphries Lab. *Foraging-variability*. <https://github.com/Humphries-Lab/Foraging-variability>.

[21] scioip34 and contributors. *ABM*: agent-based simulation framework for collective foraging with private and social visual cues. <https://github.com/scioip34/ABM>.

[22] semitable and contributors. *Level-Based Foraging (lb-foraging)*. <https://github.com/semitable/lb-foraging>.
