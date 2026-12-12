American women have voted at a higher rate than men in every presidential election since 1980, and in every national election, midterms included, since 1984. In 1964, 72% of men of voting age said they voted against 67% of women; in 2024 it was 61% of women against 57% of men. The lead is widest among the young: women aged 18 to 24 out-voted men of the same age by 7 points in 2024, while men 65 and over still voted slightly more than women of that age.

This dataset gives the share of women and of men who reported voting, and who reported being registered, in every November general election from 1964 to 2024, for all voting ages and in four age bands. For the longer history and the party gap, see Cascio and Shenhav, "A Century of the American Woman Voter" (Journal of Economic Perspectives, 2020), which draws on several surveys including this one.

## What stands out

Men out-voted women by 4.9 points in 1964. The gap closed through the 1970s, and in 1980 women's rate passed men's (59.4% against 59.1%). Men edged ahead once more in the 1982 midterms, by 0.3 points; since 1984 women have led in all 21 national elections, presidential and midterm, by up to 4.7 points (2008). In 2024 the lead was 3.6 points.

The crossover came first among the young. In 2024 women led men by 7.0 points at ages 18 to 24, 4.6 points at 25 to 44 and 3.0 points at 45 to 64; at 65 and over men still led by 1.2 points, down from 13.3 points in 1964.

## Data

Two files, one row per election year (and age band). All rates are percentages of the total voting-age population (citizens and non-citizens), as reported by respondents to the Current Population Survey's November supplement.

`data/turnout-by-sex.csv` (31 rows, 1964 to 2024), all voting ages:

- `year`: year of the November general election.
- `election`: `presidential` or `midterm`.
- `voted_male`, `voted_female`: percentage of men and of women who reported voting.
- `voted_gap`: women's rate minus men's, in percentage points (calculated for this dataset). Positive means women voted at a higher rate.
- `registered_male`, `registered_female`, `registered_gap`: the same for reported registration. From 1966.

`data/turnout-by-sex-and-age.csv` (124 rows): the same columns plus `age_group` (18 to 24, 25 to 44, 45 to 64, 65 and over).

## Caveats

- These are reported rates. People over-report voting in surveys, so the levels are higher than official turnout counts; the Census Bureau's rates are the standard source for comparing groups over time.
- Rates are for the whole voting-age population, including non-citizens, who cannot vote. Table A-1 gives citizen rates only for all sexes combined.
- Before 1972 the voting age was 21 in most states, so the 1964 to 1970 figures cover people 21 and over in most states, and the youngest band is mostly 21 to 24.
- Each figure is a survey estimate. Small differences in a single year, such as 1980 and 1982, may not be statistically significant; these files do not include standard errors.

## Source and licence

US Census Bureau, Current Population Survey, Voting and Registration Supplement, Historical Table A-1, "Reported Voting and Registration by Race, Hispanic Origin, Sex and Age Groups: November 1964 to 2024" (https://www2.census.gov/programs-surveys/cps/tables/time-series/voting-historical-time-series/hst_vote01.xlsx), from the historical time series page (https://www.census.gov/data/tables/time-series/demo/voting-and-registration/voting-historical-time-series.html), retrieved 2026-12-13.

Licence: public domain (US-PD), as a work of the US federal government (17 U.S.C. 105). Source: US Census Bureau, Current Population Survey.

Background: Elizabeth U. Cascio and Na'ama Shenhav, "A Century of the American Woman Voter: Sex Gaps in Political Participation, Preferences, and Partisanship since Women's Enfranchisement", Journal of Economic Perspectives 34(2), Spring 2020, https://www.aeaweb.org/articles?id=10.1257/jep.34.2.24.

## Cite as

US Census Bureau, Current Population Survey, Historical Table A-1 (November 1964 to 2024), retrieved 2026-12-13. Packaged as "US voter turnout of women and men since 1964", DataHub, https://datahub.io/core/us-turnout-by-sex.

## Upkeep

This is a frozen snapshot taken on 2026-12-13, covering elections to November 2024; it is not updated. `scripts/fetch.sh` downloads the Census spreadsheet into `archive/` and `scripts/build.py` rebuilds both CSVs from it.
