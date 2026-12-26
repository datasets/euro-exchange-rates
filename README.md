A euro bought $1.07 on 24 December 2026, 9% less than a year before and a third less than at its peak of $1.60 in July 2008. This dataset has the euro's rate against 39 currencies, 29 of them still quoted, by working day since it began in January 1999, as published by the European Central Bank (ECB).

## What stands out

- **The euro fell against 22 of the 29 currencies in the 12 months to 24 December 2026.** It lost 16% against the South Korean won, 14% against the Chinese yuan, 9% against the dollar and 4% against the pound. It rose 5% against the Polish zloty and 9% against the Turkish lira.
- **It hit its lowest yet against the Swiss franc**, 0.90 on 9 March 2026. In October 2007 a euro bought 1.68 francs. The Swiss central bank [held the rate above 1.20](https://www.snb.ch/en/publications/communication/press-releases/2011/pre_20110906) from September 2011 and [let go](https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115) in January 2015.
- **It hit its highest yet against the yen**, 188 on 17 April 2026.
- **The Turkish lira has collapsed.** A euro bought 9 lira at the end of 2020 and 55 on 24 December 2026.
- **It has twice been worth less than a dollar**: for most of 2000 to 2002, and on some days between August and November 2022.

## Data

- `data/daily.csv`: one row per working day, one column per currency. Each figure is how many units of that currency one euro buys.
- `data/currencies.csv`: names, dates covered, highest and lowest rate, and the euro's change over the last 12 months.

## Caveats

- **Reference rates are not the rates you get.** The ECB sets them once a day, normally from rates at about 14:10 Frankfurt time, and [strongly discourages](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) using them for payments.
- **Some currencies stop.** Bulgaria, Croatia and seven others joined the euro. The ECB [stopped giving a rouble rate](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) after 1 March 2022.
- **Some start later**: the yuan in 2005, the rupee in 2009. The Icelandic krona is blank from December 2008 to January 2018.
- **Two currencies were renumbered.** Turkey's lira lost six zeros in 2005 and Romania's leu four in July 2005. The old and new ones have separate columns, so there are 41 columns for 39 currencies.
- **For rates against the dollar**, see [exchange rates](https://datahub.io/core/exchange-rates).

## Source and licence

Source: ECB statistics, [euro foreign exchange reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html), retrieved 26 December 2026. The [ECB's policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html) lets anyone reuse its statistics free of charge, commercially too, if the source is quoted and the figures are not modified. Every rate is as published. Our compilation is CC BY 4.0.

## Upkeep

Updated daily, Monday to Friday: a job fetches the ECB's file soon after it is published and checks it. Figures quoted here and in the chart text are as of 24 December 2026.
