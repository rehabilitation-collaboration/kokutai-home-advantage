# Standing of host prefectures at Japan's National Sports Festival, 1948 to 2025: a comparison with the same prefectures in other years

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: {{notice_date|s}}.

This article replaces the version posted on SSRN on 4 August 2026 (abstract 7213698), which is retracted. The main analysis of that version compared hosts only with a random draw from the 47 prefectures. It said that the host advantage arose without any rule favouring hosts, but the rules let hosts enter without regional qualifying. It said that scores by sport were public for two editions only, but we found five. It also left out the 2023 edition, and changed its main test, without saying so. The finding that hosts are placed high remains. The other analyses are replaced or withdrawn. The first version is kept in the repository under the tag v1.0-as-posted, and CORRECTIONS.md lists the corrected items.

End of Notice.

## Abstract

Background: The host of Japan's National Sports Festival usually wins the overall title, the Emperor's Cup. How the same prefectures do in other years has not been described over its whole history, and little is known about differences between sports.

Methods: We used the published top eight prefectures of {{n_editions|n}} editions from 1948 to 2025. For each edition, we compared the host's standing with that of the same prefecture in editions within 10 years that it did not host. For five editions with scores by sport, we compared the host-year gain between 11 sports classed as judged and the other sports.

Results: Hosts won the Emperor's Cup in {{own.emperor.1.hosts_in_top_k|n}} of {{own.emperor.1.n|n}} editions ({{own.emperor.1.rate|pct1}}%), against a mean of {{own.emperor.1.own_rate|pct1}}% for the same prefectures in other years (difference {{own.emperor.1.diff|pct1}} percentage points, 95% CI {{own.emperor.1.diff_ci.0|pct1}} to {{own.emperor.1.diff_ci.1|pct1}}). They won {{periods.emperor.1964-2015.1.x|n}} of {{periods.emperor.1964-2015.n|n}} editions from 1964 to 2015 and {{periods.emperor.2016-2025.1.x|n}} of {{periods.emperor.2016-2025.n|n}} from 2016, and were first or second in all eight. The gain was larger in judged sports than in other sports, by {{sports.main.difference.mean|f1}} points per sport in the Emperor's Cup ({{sports.main.difference.ci.0|f1}} to {{sports.main.difference.ci.1|f1}}) and by {{sports.empress.difference.mean|f1}} in the women's Empress's Cup ({{sports.empress.difference.ci.0|f1}} to {{sports.empress.difference.ci.1|f1}}).

Conclusions: Prefectures stood far higher in the year they hosted than in other years. The gain was larger in judged sports, less clearly so for women, but these data cannot separate judging from exemption from qualifying or from preparation by the host.

Keywords: home advantage; host effect; National Sports Festival; Kokutai; judging; Japan.

## Introduction

Japan's National Sports Festival (Kokutai) is a yearly competition between the 47 prefectures. The main meet rotates among them, and the host is in practice known about 10 years ahead [1]. The prefecture with the most points over all sports receives the Emperor's Cup, and the one with the most points in women's events receives the Empress's Cup.

Hosts have won the Emperor's Cup so regularly since 1964 that the pattern has itself been criticised [2]. An analysis of 2003 to 2011 found more points in the host year, in the three years before it and in the six years after it [3]. One reason often given is a rule. Prefectures must qualify through regional meets in many sports, but the host may enter without qualifying [4,5].

At the Summer Olympics, home advantage was found in events that depend on subjective decisions, with little or none in athletics and weightlifting [6]. Whether the gain of Kokutai hosts also differs between sports is not established.

The first version of this study compared hosts with a random draw of prefectures, which cannot show whether strong prefectures happened to host [7]. Here we ask how much more often a prefecture is placed high when it hosts than in other years, and whether hosts gain more in some types of sport.

## Methods

### Design and data

This is a descriptive study of published results, reported following the STROBE statement where it applies [8]. It was not registered.

The Nagano Prefecture Sports Association publishes the top eight prefectures for both cups from the 3rd edition (1948) to the 79th (2025) [9]. We left out 2020 and 2021, when no main meet was held, and 1951 to 1954, for which this source gives only separate standings by season. We included the special edition of 2023, held by Kagoshima in place of 2020. This gave {{n_editions|n}} editions and {{n_host_prefectures|n}} host prefectures. For 1993, which two prefectures hosted, the first one listed by the Japan Sport Association was used.

Scores by prefecture and sport were found for five editions: 2018 (Fukui), 2022 (Tochigi), 2023 (Kagoshima), 2024 (Saga) and 2025 (Shiga). They came from the Japan Sport Association and, for 2018 and 2022, from the host prefectures. The three winter sports were left out because their hosts are chosen separately. The score includes 10 points for taking part in the meet or in regional qualifying [4]. A prefecture with no score in a sport was given zero.

### Comparison with other years

For each edition we recorded whether the host was first, in the top three and in the top eight. From this we subtracted the share of editions in which the same prefecture reached that standing without hosting, among editions within 10 years. Shares and differences were averaged over editions. The 95% confidence interval of the difference came from 10,000 bootstrap samples of host prefectures. Three sensitivity analyses used all other years, left out the three years on each side of the host year, and restored 1951 to 1954 (summer and autumn standings) without 2023, as in the first version.

For three periods we also give the share of editions that the host won, with Wilson 95% confidence intervals. Earlier work dates the run of host victories from 1964 [2,5]. We chose 2016 as the start of the last period after seeing the results, so we did no test between periods.

### Comparison between sports

For each sport we took the prefecture's score minus the mean of the other 46. The host-year gain is this value in the host year minus its mean in the other editions that held the sport. Of 38 sports in the Emperor's Cup, 37 per edition (33 or 34 in the Empress's Cup), we classed 11 as judged, as in the first version, because judging or refereeing plays a large part in most of them. These were gymnastics, equestrian, kendo, judo, karate, naginata, jukendo, boxing, fencing, wrestling and sumo. The other {{sports.n_other|n}} were timed, measured, target, team or racket sports.

For each host we averaged the gain over judged sports and over other sports, and took the difference. We report the mean of the five differences with a 95% t interval. It treats the hosts as independent, although their comparison scores overlap. The Emperor's Cup was used because it includes the women's scores. Three sensitivity analyses counted team and racket sports as judged, as the Olympic study grouped team games [6], put scores in standard deviations within each sport and edition, and used the Empress's Cup.

### Changes from the first version

Early drafts of the first version named the difference between types of sport as the main test. It was not significant, and the comparison of hosts with chance was then made the main test. The first version did not say this. The present analyses were fixed before they were run, but after the results of the first version and of an audit of it (see Declarations) were known. The audit had already given the rates by period and similar comparisons of sports, with a larger difference in the Emperor's Cup than in the Empress's Cup. The comparison of standings with the same prefecture in other years was new. One planned analysis, by the number of prefectures that can enter a sport, was left out after its results were seen, because they changed with the classification of single sports. It is described in the repository.

## Results

### Host years and other years

Hosts won the Emperor's Cup in {{own.emperor.1.hosts_in_top_k|n}} of {{own.emperor.1.n|n}} editions, and Tokyo won the other 15. No prefecture except Tokyo won it in a year it did not host. The mean share for the same prefecture in nearby editions was {{own.emperor.1.own_rate|pct1}}%, a difference of {{own.emperor.1.diff|pct1}} percentage points (95% CI {{own.emperor.1.diff_ci.0|pct1}} to {{own.emperor.1.diff_ci.1|pct1}}). Differences were also large for the Empress's Cup and for the top three and top eight (Table 1). In the sensitivity analyses the difference for winning the Emperor's Cup was between {{own_sensitivity.original_75_editions.emperor.1.diff|pct1}} and {{own_sensitivity.all_other_years.emperor.1.diff|pct1}} points.

### Periods

Hosts won the Emperor's Cup in {{periods.emperor.1948-1963.1.x|n}} of {{periods.emperor.1948-1963.n|n}} editions up to 1963 ({{periods.emperor.1948-1963.1.rate|pct1}}%, 95% CI {{periods.emperor.1948-1963.1.ci.0|pct1}} to {{periods.emperor.1948-1963.1.ci.1|pct1}}). They won {{periods.emperor.1964-2015.1.x|n}} of {{periods.emperor.1964-2015.n|n}} editions from 1964 to 2015 ({{periods.emperor.1964-2015.1.rate|pct1}}%, 95% CI {{periods.emperor.1964-2015.1.ci.0|pct1}} to {{periods.emperor.1964-2015.1.ci.1|pct1}}), and {{periods.emperor.2016-2025.1.x|n}} of {{periods.emperor.2016-2025.n|n}} editions from 2016 ({{periods.emperor.2016-2025.1.rate|pct1}}%, 95% CI {{periods.emperor.2016-2025.1.ci.0|pct1}} to {{periods.emperor.2016-2025.1.ci.1|pct1}}). For the Empress's Cup the counts were {{periods.empress.1948-1963.1.x|n}}, {{periods.empress.1964-2015.1.x|n}} and {{periods.empress.2016-2025.1.x|n}}. In all eight editions from 2016, the host was first or second in both cups (Figure 1).

### Types of sport

The host-year gain was {{sports.main.judged.mean|f1}} points per sport in judged sports and {{sports.main.other.mean|f1}} in other sports. The difference was {{sports.main.difference.mean|f1}} points (95% CI {{sports.main.difference.ci.0|f1}} to {{sports.main.difference.ci.1|f1}}) and had the same direction for all five hosts (Figure 2). It was smaller when team and racket sports were counted as judged, and in the Empress's Cup (Table 2).

## Discussion

Prefectures were placed first far more often in the year they hosted than in nearby years, and only Tokyo won the Emperor's Cup without hosting. Lasting differences in strength between prefectures cannot by themselves explain this.

This agrees with the higher points of hosts reported for 2003 to 2011 [3]. Our results do not show what produces the gain. Hosts prepare athletes for years, and points were already higher in the three years before hosting [3]. Hosts may also skip regional qualifying. A study of five earlier hosts judged that this rule helped them, but that they would have won without it [5].

The gain was larger in judged sports, as at the Olympics [6]. It is not evidence of biased judging. Exemption from qualifying, training, venues and athletes who move to the host prefecture could also differ between sports.

This study has five main limitations. First, only one prefecture won each year, so regular host victories lower the rate at which prefectures win in other years. This matters less for the top eight. Second, preparation, movement of athletes and exemption from qualifying were not measured.

Third, the standings come from one secondary source. For the Empress's Cup, the source does not name six prefectures tied for seventh in 1958, possibly including the host, and it lists one prefecture twice in 1992. We counted prefectures not named as below eighth, and corrected one entry, the eighth place of 2008. The host's rank agreed with Japan Sport Association documents for 2003 to 2012, when every host was first, and with summed scores for the five editions above.

Fourth, the comparison between sports rests on five hosts. Most of their comparison years lie within three years of hosting. The study of 2003 to 2011 found that hosts already had more points in such years [3]. If this also holds for these five hosts, the gains are underestimated. Fifth, the way points were counted changed over the years [5], so early standings are not strictly comparable with later ones.

## Declarations

**Research conduct and use of AI:** Claude (Anthropic) wrote the code, ran the analyses and drafted the text of both versions under the direction of the author, who chose the topic and approved the work. The first version, prepared with Claude Opus 4.7, described this use more narrowly. It was revised after comments from ChatGPT (OpenAI), not after peer review, and wrongly said that all numbers and references had been checked. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6. The author takes responsibility for the content.

**Ethics:** This study used only published standings and scores of prefectures. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026), research using only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)) [10]. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The standings, scores and code of this version are in the v2 folder of https://github.com/rehabilitation-collaboration/kokutai-home-advantage. The addresses of the source pages are listed in v2/README.md.

## References

1. Japan Sport Association. Outline of the Japan Games, detailed version (in Japanese). https://www.japan-sports.or.jp/Portals/0/data/kokusupo/deta2.pdf. Accessed 11 December 2026.
2. Suetsugu M. Issues emerging from the karate competition results of the National Sports Festival (in Japanese). Bulletin of the Institute of Liberal Arts and Sciences, Komazawa University. 2024;18:137-153. https://cir.nii.ac.jp/crid/1390303254959134848
3. Funahashi H, Hibino M, Ishiguro E, Mano Y. Determinants of success at the National Sports Festival: economic analysis using prefectural panel data (in Japanese). Japanese Journal of Sport Management. 2016;8(1):17-33. doi:10.5225/jjsm.2016-002
4. Japan Sport Association. Rules for holding the Japan Games, with the entry table for the 78th edition (in Japanese). https://www.japan-sports.or.jp/Portals/0/data/kokutai/jg_kitei_100.pdf. Accessed 11 December 2026.
5. Chiba T. Factors underlying host-prefecture victories at the National Athletic Meet (in Japanese). Proceedings of the Japanese Society of Physical Education. 1987;38A:204. doi:10.20693/jspeconf.38a.0_204
6. Balmer NJ, Nevill AM, Williams AM. Modelling home advantage in the Summer Olympic Games. J Sports Sci. 2003;21(6):469-478. doi:10.1080/0264041031000101890
7. Shirai M. Host-prefecture top-k concentration at Japan's Kokutai: descriptive evidence from 75 completed editions (1948-2025) with an exploratory sport-type comparison (2024-2025). SSRN; posted 4 August 2026. Abstract 7213698. Retracted and replaced by this article.
8. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
9. Nagano Prefecture Sports Association. Top-ranked prefectures of past editions (in Japanese). https://www.nagano-sports.or.jp/kokutai/record/high_rank.html. Accessed 11 December 2026.
10. Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry. Ethical Guidelines for Medical and Biological Research Involving Human Subjects. 23 March 2021, partially amended on 10 March 2022, 27 March 2023 and 27 August 2026 (in Japanese). https://www.mhlw.go.jp/content/001743409.pdf

## Tables and figures

**Table 1.** Standing of prefectures in the year they hosted and in editions within 10 years that they did not host. Equal chance is the rate if each of 47 prefectures were equally likely. CI, confidence interval.

[[Table 1: ../results/table1.md]]

**Table 2.** Host-year gain in points per sport, mean of five hosts (95% confidence interval). The gain is relative to the other 46 prefectures and to the same prefecture in the other editions that held the sport.

[[Table 2: ../results/table2.md]]

**Figure 1.** Rank of the host prefecture by year. Open circles are the four editions left out of the analysis, drawn from the summer and autumn standings. Dashed lines mark the starts of the periods in 1964 and 2016.

[[Figure 1: ../results/figure1.png]]

**Figure 2.** Host-year gain in judged sports and in other sports for each of the five hosts, Emperor's Cup.

[[Figure 2: ../results/figure2.png]]
