# Berlin: city notes

This file holds what is specific to Berlin. The method, scoring rules, schema and replication prompt are in the [central search method](../../research/README.md).

- **Chapter:** [Berlin dbt Meetup](https://www.meetup.com/berlin-dbt-meetup/), data in `berlin_dbt_companies.json`
- **Region:** the Berlin metro area. Commuter towns within about an hour count, such as Potsdam.
- **First built:** 2026-09-23
- **Starting point:** the Berlin search starts from **public content**: blog posts, talks, case studies, podcasts and other meetups' line-ups. It adds job ads as a second signal. The Lithuania search, by contrast, started from job ads.
- **Reference file:** this file's `metadata.field_definitions` is the reference copy for every city ([§4](../../research/README.md#4-shared-schema-version-3)).

<!-- at-a-glance:start -->
**At a glance** (version 14, 2026-12-29)

| | Count |
|---|---|
| Companies | 235 |
| People | 259 |
| Tier 1 leads | 35 |
| First-time speakers (publish, no talk yet) | 35 |
| Proven speakers | 202 |
| Spoke at this chapter before | 28 |
| Based in the region | 146 |
| Based elsewhere | 20 |
| Location unknown | 93 |
| With a LinkedIn profile | 197 |
| Job ads mentioning dbt | 203 |
| Past chapter meetups | 15 |
<!-- at-a-glance:end -->

## 1. Where to look in Berlin

### Company blogs and case studies

- **Scale-ups and corporates scanned (2026-09):** GetYourGuide, Delivery Hero, Zalando, HelloFresh, N26, Trade Republic, SumUp, Taxfix, Contentful, Babbel, Omio, Raisin, Personio, Kleinanzeigen, idealo, Auto1, Flink, Choco, Wolt, Blinkist, Urban Sports Club, Forto, Sennder, OneFootball, Ecosia, Enpal, TIER/Dott, Kaufland e-commerce, Billie, SoundCloud and others.
- **Vendors and consultancies scanned:** Y42, dltHub, Gemma Analytics, diconium, Kestra, Tasman, SYNQ, Xebia.
- **[getyourguide.careers/posts](https://www.getyourguide.careers/posts):** the most active Berlin dbt writer. Posts cover dbt on Databricks, Cosmos and AI-generated docs.
- **dbt Labs case studies:** they name the data lead and give concrete numbers, for example Enpal and TIER.
- **Blog list:** the scanned URLs are in `sources.company_blogs_scanned` and in each company's `other_evidence[type=blog_scanned]`.

### Data Berlin

Data Berlin is Berlin's largest general data meetup and job board, run by Francesco "mucio" Mucio. Its channels are in `community_channels`, and their URLs in `sources.data_berlin`.

- **Luma line-ups:** [lu.ma/data-berlin](https://lu.ma/data-berlin) has line-ups since November 2025.
- **meetup.com line-ups:** [meetup.com/data-berlin](https://www.meetup.com/data-berlin/events/?type=past) has events from May 2023 onwards. Each event page lists every talk with the speaker's name, role and company.
- **Newsletter:** [databerlin.substack.com](https://databerlin.substack.com/archive) issues (`/p/data-berlin-<N>`) name only events and hosts, never speakers. They are still useful for collecting event URLs.
- **Partner events:** events on the Data Berlin Luma calendar, such as OSA Community and Metabase × dltHub, are tagged in `speaker_evidence.event` as "(partner event on the Data Berlin calendar)".
- **Scoring Data Berlin speakers:** every speaker became a person, with the talk as `speaker_evidence`. Tier 2 for talks relevant to a dbt meetup, tier 3 for vendor pitches, pure ML or LLM, and marketing-science talks.
- **Job board, dbt skill page:** [databerlin.net/skills/dbt](https://databerlin.net/skills/dbt) pulls ads directly from company ATS platforms and tags skills automatically from the ad text. On 2026-09-23 it listed 89 open Berlin roles at 70 companies. Each role became a `job_postings` entry with source "Data Berlin job board". It is plain server-rendered HTML, so one fetch reads it.

### Companies and job ads

- **Data Berlin job board (2026-12-28):** it listed 88 roles at 68 companies. 74 were new, from 40 companies not yet in the file. Reading 22 role pages made 13 of those companies strong, among them Tourlane, think-cell, KoRo, Rabot Energy and Project A Ventures. Finn was raised to strong.
- **Data Berlin job board (2026-10-01):** [databerlin.net/skills/dbt](https://databerlin.net/skills/dbt) listed 77 roles. 5 came from companies not yet in the file. Reading 14 role pages raised 6 companies to strong, because their ads require dbt.
- **Company job boards:** the open Greenhouse, Lever and Ashby job APIs (`boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true`, `api.lever.co/v0/postings/<slug>?mode=json`, `api.ashbyhq.com/posting-api/job-board/<slug>`) return the full ad text, so one call per company checks for the whole word dbt and the location. About 30 of 70 Berlin employers tried have a board. Superchat, Yazio, Taktile, GetYourGuide, Enpal, Doctolib, Solaris and Zenjob have Berlin ads that mention dbt.
- **[arbeitnow.com API](https://www.arbeitnow.com/api/job-board-api):** `?page=N` returns German job ads with full text. 14 pages (1,851 ads) were read before it returned HTTP 429. It added Good Hood (nebenan.de) and Real Digital.
- **HN Who is hiring:** the Algolia search for "dbt berlin" gave 4 companies with Berlin roles and dbt in the stack: Seen Finance, dotplay.games, WAY and Return.
- **[applydata data engineering meetup](https://www.meetup.com/applydata-berlin/events/?type=past):** its line-ups at the diconium office name dbt talks. They raised Ratepay and diconium to strong.
- **Company job boards (2026-12-28):** 31 boards were found from 51 slugs. Taktile added one Berlin role with dbt as a plus. The dbt roles at GetYourGuide, Solaris, SumUp, Almedia and ClickHouse were the same roles as on the Data Berlin board. None of the older ATS ads in the file are still listed.

### Other Berlin data meetups

- **Groups with line-ups since September 2026:** [PyData Berlin](https://www.meetup.com/pydata-berlin/), the [Berlin Apache Airflow meetup](https://www.meetup.com/berlin-apache-airflow-meetup-group/), [BEADS](https://www.meetup.com/beads-berlin-ecosystem-for-analytics-and-data-systems/), [Microsoft Data & AI Berlin](https://www.meetup.com/microsoft-data-ai-berlin/), the [Berlin Apache Kafka meetup](https://www.meetup.com/berlin-apache-kafka-meetup-by-confluent/), [Analytics Pioneers Berlin](https://www.meetup.com/analytics-pioneers-berlin/) (online trainings) and [DataTalks.Club](https://www.meetup.com/berlin-datatalks-club/) (online sessions). Give their talks a `content_id` of `<community>-<date>-<slug>`.
- **Hosts are the best location source:** Meetup event hosts show their member city, which placed the Microsoft Data & AI Berlin organisers.

### Women-in-data communities

- **How people are found:** speakers and organisers come from these communities' own events and are tagged `sourced_via: women_in_data_community`. Nobody's gender is recorded. Pronouns are recorded only when self-published.
- **[PyLadies Berlin](https://www.meetup.com/pyladies-berlin):** the best source. Its themed data talk nights, such as 12 Nov 2024, had dbt and dlt talks. Its listings show speakers' own pronouns. Newer events added Anne Sehnal and Cassandra Milbradt of d-fine ([AI agents workshop](https://www.meetup.com/pyladies-berlin/events/314645733/), May 2026), and Claudia Stangarone and Helen FitzGerald of Bettermile ([delivery-risk talk](https://www.meetup.com/pyladies-berlin/events/304510252/), January 2025). The organiser Vanessa Fonseca is a connector.
- **[Women in Big Data Berlin](https://www.meetup.com/women-in-big-data-berlin-meetup-group):** speakers and the founder. Its [January 2025 data and governance evening](https://www.meetup.com/women-in-big-data-berlin-meetup-group/events/305143951/) added Silke Kaiser (Hertie School) and Martin Manhembué (data quality with AI agents).
- **[AWS Women's User Group Berlin](https://www.meetup.com/berlin-amazon-web-services-meetup-group/):** its [April 2025 online session with Women on Snowflake](https://www.meetup.com/berlin-amazon-web-services-meetup-group/events/307161270/) gave Anastasiia Stefanska (TUI) and Isabella Renzetti, both Snowflake Data Superheroes. Its 4 organisers (Ruth Otero, Sana Shah, Shabnam Motamedirad and Linda Mohamed) are connectors.
- **[Women on Snowflake](https://usergroups.snowflake.com/women-on-snowflake/):** an online Snowflake user group led by the same two people. It runs hands-on labs and Women in Data breakfasts at Snowflake World Tour stops.
- **[Women Techmakers Berlin](https://www.meetup.com/wtm-berlin):** speakers with data talks.
- **[Women+ in Data/AI Festival](https://women-in-data-ai.tech):** the 2023–2024 editions, with a data engineering track. Martina Freers (INNOQ), who leads it, is a connector.
- **Also checked:** WomenTech Network Berlin, Berlin WiMLDS and PyLadies at PyCon DE.
- **Connectors:** the PyLadies Berlin organisers, the WiBD Berlin founder and the AWS Women's User Group organisers are tier `connector`.

### Conferences, newsletters and podcasts

- **Conference agendas:** dbt Summit, Coalesce, Databricks Data + AI Summit, [Berlin Buzzwords](https://program.berlinbuzzwords.de/), [PyCon DE & PyData](https://pretalx.com/pyconde-pydata-2026/) and the [applydata Data Engineering MeetUp](https://applydata.io/data-engineering-meetup/). The URLs are in `sources.conference_agendas`.
- **Newsletters:** Substack and Medium, for example Jimmy Pang's Data Biz.
- **YouTube and podcasts:** BARC and Modern Data Show.
- **Chapter history:** past talks come from `../enriched/berlin-dbt-meetup.json`. Torsten Glunde, for example, spoke at Data Berlin in Feb 2026 and at the Berlin dbt Meetup in Apr 2026.

### People's own writing

- **Own channels (2026-12):** 6 of 129 tier 1, tier 2 and connector people write on a channel of their own. They are Jake Mongaya ([jakemongaya.com](https://jakemongaya.com)), Jimmy Pang ([Data Biz](https://jimmypang.substack.com)), Andre Wagner ([wagand.github.io](https://wagand.github.io)), Victoria Perez Mola and Elisabeth Reitmayr (Medium) and Francesco Mucio ([Data Berlin](https://databerlin.substack.com)). Most Berlin leads write on their company's blog instead.
- **LinkedIn posts:** 3 posts from 2024 onwards matched a recorded profile slug, by Victoria Perez Mola, Mikkel Dengsøe and Adrian Brudaru.
- **New writers:** Data Engineering Weekly led to the [Zalando engineering blog](https://engineering.zalando.com/), and dev.to's API led to Christian Richter. The dbt Developer Blog has no author outside dbt Labs at a Berlin company.

### LinkedIn and locations

- **LinkedIn in v3:** only the tier-2 Data Berlin speakers were searched.
- **Pronouns:** a check of 80 tier-1 and tier-2 people in September 2026 found none in LinkedIn search results. 3 people have self-stated pronouns.
- **Locations (v6):** Meetup host and RSVP lists tied to the person placed people, as did recent in-person talks at Data Berlin and other Berlin events by people whose employer has a Berlin office.

### How the first run was split

- **Parallel runs:** the first company-blog sweep; the first people sweep; blogs batch A (large scale-ups); blogs batch B (vendors, consultancies and smaller scale-ups); LinkedIn URLs in 3 batches; and Data Berlin meetup line-ups.
- **Direct read:** the job-board page, with one fetch.
- **Merge:** one builder script merged the records and applied the shared schema.

## 2. What didn't work here

- **Data Berlin newsletter, for speakers:** it names events and hosts only.
- **Data Berlin YouTube:** the channel page and RSS feed returned no videos, so recordings aren't linked yet.
- **dbt Slack #local-berlin:** can't be searched from outside Slack.
- **Quiet scale-up blogs:** N26, SumUp, Babbel, Omio, Solaris, Auto1, SoundCloud and Urban Sports Club engineering have been quiet since 2023.
- **Women-in-data groups with no active Berlin chapter or speaker lists for 2023–26:** [R-Ladies Berlin](https://www.meetup.com/rladies-berlin/) (last event November 2020), Women in Data, WiDS, She Loves Data, Women in AI, Girls in Tech and Ladies of Code.
- **Inactive as of 2026-12:** the Databricks Berlin user group last met on 9 September 2026, Tableau Berlin in 2019, and the Women on Snowflake Meetup group is inactive. Women Techmakers Berlin and GDG/DevFest had no data talks.
- **Blocked (HTTP 403):** the Delivery Hero blog and the Snowflake World Tour agenda.
- **Inactive or paused since the last run:** [Berlin WiMLDS](https://www.meetup.com/Berlin-Women-in-Machine-Learning-and-Data-Science/) last met in November 2023. The [Women+ in Data/AI Festival](https://women-in-data-ai.tech/) is paused in 2025.
- **Women-in-tech groups with no data talks:** [Women Techmakers Berlin](https://www.meetup.com/wtm-berlin/) in 2025–26 (roundtables, IWD, AI and careers), [Empowered in Tech](https://www.meetup.com/empowered-in-tech/), [IT_Frauen Berlin](https://www.meetup.com/it_frauen-berlin/) and AI for Women Berlin (no events).
- **Data Berlin talks as dbt evidence:** none of the 78 talk descriptions mentioned dbt. The programme has been heavy on AI and agents since 2025.
- **GitHub code search:** `filename:dbt_project.yml org:<org>` found no public dbt project in the orgs tried. The search rate limit cut several calls short. Orgs tried: idealo, Zalando, Flink, JustWatch, Delivery Hero, Ecosia, HelloFresh, Taxfix, Contentful, GetYourGuide, Trade Republic, N26 and Gemma Analytics (only its dbt utilities).
- **Job boards with no Berlin dbt ad:** idealo, Zalando, Bolt, Delivery Hero, Taxfix, Omio and Sennder have no open Greenhouse, Lever or Ashby board. Flink, JustWatch, Scout24, GROPYUS, N26, HelloFresh, Contentful, Babbel and Raisin have one, but no Berlin ad there mentions dbt.
- **dbt Labs case studies:** only Enpal and TIER are Berlin companies, and both were already in the file.
- **Meetup venues for companies:** the 2024–26 venues of Data Berlin, PyData Berlin and the Berlin Airflow meetup were already in the file or were event spaces. Bonial hosted PyData Berlin in November 2024, but nothing ties it to dbt. BEADS and Analytics Pioneers Berlin meet at a university or online.

## 3. Companies looked at

- **GetYourGuide** is the most active Berlin dbt writer, and several of the strongest leads work there.
- **Different stacks:** Zalando uses Databricks Metric Views, and idealo uses Spark and Glue. Both have `dbt_signal: none`.
- **Most dbt hiring (Data Berlin board):** Fivetran, Statista, Grafana Labs, Redcare Pharmacy, Europace, SumUp, Zendesk, N26 and Alpaca.
- **Roles based elsewhere:** some roles on the Berlin board are remote or outside Berlin, such as Fivetran's Costa Rica role and Grafana's Sweden and Spain roles.

<!-- companies:start -->
234 companies and communities were looked at. A company is local when it has people or roles in the region.

<details><summary><b>Strong dbt use</b> (53)</summary>

Alpaca, Bolt (local presence not confirmed), Choco, Contentful, Cosuno, dbt Labs (Berlin staff), Deepnote (local presence not confirmed), Delivery Hero, diconium, dltHub, Ecosia, Enpal, Euno (local presence not confirmed), Eye Security, Finn, Flinn, FlixMobility, FTAPI (local presence not confirmed), Funke Mediengruppe, Gemma Analytics, GetYourGuide, Good Hood GmbH (nebenan.de), Harvey (local presence not confirmed), HelloFresh, Hiflylabs (local presence not confirmed), Kestra (local presence not confirmed), Kleinanzeigen (ex-eBay Kleinanzeigen / Adevinta), KoRo, Lightdash, MotherDuck (local presence not confirmed), N26, Nimbus Intelligence (local presence not confirmed), Octopus Energy Group, Peec.ai, PERGOLUX, Personio, PMI (local presence not confirmed), Project A Ventures, Rabot Energy, Ratepay, SumUp, Superchat, SYNQ (acquired by Coalesce) (local presence not confirmed), Tasman Analytics (local presence not confirmed), Taxfix, think-cell, TIER (now Dott), Tourlane, Vinted, voize, Wooga, Y42, Yazio

</details>

<details><summary><b>Some dbt signal</b> (103)</summary>

1Global, 1KOMMA5°, About You, aconium GmbH, adsquare, Almedia, AroundHome, Arsipa GmbH (local presence not confirmed), AutoScout24 (local presence not confirmed), AutoStore, Babbel, Bettermile, Bikeleasing Gruppe, Billie, Blinkist, Cara Care, CarOnSale, celebrate company GmbH, Christ & Company, ClickHouse, Correlation One, CoW DAO (local presence not confirmed), Cursor, Dataciders, DataTalks.Club, Digital Charging Solutions (local presence not confirmed), Doctolib, Doodle (local presence not confirmed), dotplay.games, Eberlein Kunz, Enfuce, Europace AG, Eventim, EY, finanzen.net GmbH, Fivetran, Forto, getolo, Gigs, GlassDollar, GLS/NXT, Grafana Labs, Hack The Box (local presence not confirmed), HubSpot, ista, Jupus, Just Eat Takeaway / Lieferando (local presence not confirmed), Kaufland e-commerce, Knowunity, Kolibri Games, Leadfeeder, Liqid, mobile.de, Moonfare, n8n, Nansen, neuefische, Omio, OneFootball, Ostrom, Packmatic, Pennylane (local presence not confirmed), Phantom (local presence not confirmed), Planet, Qonto, Qualifyze, Raisin, rebuy, ReCare Solutions (local presence not confirmed), Redcare Pharmacy, Return, Riverty, RoomPriceGenie (local presence not confirmed), RSG Group GmbH, Scalable Capital, Seen Finance, Seqana GmbH, Shine, Shopware, Smartbroker, Smoobu, Snowflake, Solaris Bank, SoundCloud (local presence not confirmed), Springer Nature, StackFuel, Statista, Supabase (local presence not confirmed), Taktile, Team Passerelle, The Pioneer, Tierarzt Plus Partner, Trade Nation (local presence not confirmed), Trade Republic, Trawa, Urban Sports Club, Veeva Systems, Vestiaire Collective, WAY, Wikimedia Foundation, Wolt, Zendesk, Zenjob

</details>

<details><summary><b>dbt as a nice-to-have</b> (1)</summary>

Real Digital

</details>

<details><summary><b>Not verified</b> (72)</summary>

29FORWARD (local presence not confirmed), Alligator Company (local presence not confirmed), Altinity (local presence not confirmed), Amazon (local presence not confirmed), Amazon Web Services, Apheris (local presence not confirmed), AstraZeneca (local presence not confirmed), Astronomer (local presence not confirmed), Bayer (local presence not confirmed), Bayerischer Rundfunk (local presence not confirmed), BIFOLD, Bonial, Bruin, Cognee, Confluent (local presence not confirmed), Databricks (local presence not confirmed), Decodable (local presence not confirmed), Deloitte (local presence not confirmed), DEMICON (local presence not confirmed), DHL (local presence not confirmed), Digital Pills (local presence not confirmed), DocMorris, Dremio (local presence not confirmed), EDB (local presence not confirmed), EQOM Group (local presence not confirmed), Equal Experts (local presence not confirmed), Exasol (local presence not confirmed), Exxeta (local presence not confirmed), FGS Global, Flink, GlassFlow, Glow25 GmbH (local presence not confirmed), GROPYUS, Hasso Plattner Institute, HelloPrint (local presence not confirmed), Impact Operations (local presence not confirmed), JustWatch, Keboola (local presence not confirmed), Kertos (local presence not confirmed), Langfuse (local presence not confirmed), Lessmore (local presence not confirmed), Look Beyond Solutions (local presence not confirmed), Manychat (local presence not confirmed), Mathemalytics (local presence not confirmed), Metabase (local presence not confirmed), METRO.digital, MILES Mobility, Miro (local presence not confirmed), nao Labs, Natsana GmbH (local presence not confirmed), Neugelb Studios (Commerzbank), Neuralk (local presence not confirmed), Picnic Technologies (local presence not confirmed), RisingWave (local presence not confirmed), SAP, Schüttflix (local presence not confirmed), Scout24, ScramDB (local presence not confirmed), Siemens Healthineers (local presence not confirmed), SirDash (local presence not confirmed), Snap (local presence not confirmed), Southbridge AI (local presence not confirmed), Squad Helios (local presence not confirmed), StepStone (local presence not confirmed), thermondo, Tower.dev, TUI (local presence not confirmed), Twelve Labs (local presence not confirmed), Vakamo (local presence not confirmed), Wandernary (local presence not confirmed), Zattoo, zerobang (local presence not confirmed)

</details>

<details><summary><b>Uses a different stack</b> (5)</summary>

d-fine, Data Berlin (newsletter & meetup), idealo, Thoughtworks, Zalando

</details>

<details><summary><b>Blogs and sites scanned</b> (25)</summary>

- https://bolt.eu/en/blog/
- https://careers.wolt.com/en/blog/tech
- https://choco.com/us/stories
- https://databerlin.substack.com/
- https://deliveryhero.jobs/blog/
- https://dev.to/berlin-tech-blog
- https://dlthub.com/blog
- https://engineering.hellofresh.com/
- https://engineering.urbansportsclub.com/
- https://engineering.zalando.com/
- https://kaufland-ecommerce.com/en/blog/
- https://kestra.io/blogs
- https://medium.com/berlin-tech-blog
- https://medium.com/idealo-tech-blog
- https://medium.com/inside-sumup
- https://medium.com/insiden26
- https://medium.com/justeattakeaway-tech
- https://medium.com/omio-engineering
- https://medium.com/onefootball-locker-room
- https://medium.com/taxfix
- https://traderepublic.substack.com/archive
- https://vinted.engineering/
- https://www.getyourguide.careers/posts
- https://www.tasman.ai/news
- https://www.y42.com/blog

</details>

<details><summary><b>Other sources checked</b> (93)</summary>

- [Meetup gql2 groupSearch near Berlin (women-in-data queries)](https://www.meetup.com/gql2#groupSearch-berlin-wid)
- [PyLadies Berlin 2025-2026 events (Meetup gql2)](https://www.meetup.com/pyladies-berlin/events/?type=past)
- [Women in Big Data Berlin 2025-2026 events (Meetup gql2)](https://www.meetup.com/women-in-big-data-berlin-meetup-group/events/?type=past)
- [AWS Women's User Group Berlin 2025-2026 events (Meetup gql2)](https://www.meetup.com/berlin-amazon-web-services-meetup-group/events/?type=past)
- [Women Techmakers Berlin 2025-2026 events (Meetup gql2)](https://www.meetup.com/wtm-berlin/events/?type=past) (nothing useful)
- [Women on Snowflake user group page](https://usergroups.snowflake.com/women-on-snowflake/)
- [Women+ in Data/AI Festival site](https://women-in-data-ai.tech/) (nothing useful)
- [Empowered in Tech (Meetup gql2)](https://www.meetup.com/empowered-in-tech/) (nothing useful)
- [R-Ladies Berlin (Meetup gql2)](https://www.meetup.com/rladies-berlin/) (nothing useful)
- [Berlin WiMLDS (Meetup gql2)](https://www.meetup.com/Berlin-Women-in-Machine-Learning-and-Data-Science/) (nothing useful)
- [IT_Frauen Berlin and AI for Women Berlin (Meetup gql2)](https://www.meetup.com/it_frauen-berlin/) (nothing useful)
- [Data Berlin job board, dbt skill page](https://databerlin.net/skills/dbt)
- [Greenhouse API: superchat](https://boards-api.greenhouse.io/v1/boards/superchat/jobs?content=true) (nothing useful)
- [Ashby API: yazio](https://api.ashbyhq.com/posting-api/job-board/yazio) (nothing useful)
- [Ashby API: taktile](https://api.ashbyhq.com/posting-api/job-board/taktile)
- [Ashby API: GetYourGuide](https://api.ashbyhq.com/posting-api/job-board/getyourguide)
- [Ashby API: enpal](https://api.ashbyhq.com/posting-api/job-board/enpal) (nothing useful)
- [Ashby API: doctolib](https://api.ashbyhq.com/posting-api/job-board/doctolib) (nothing useful)
- [Greenhouse API: solarisbank](https://boards-api.greenhouse.io/v1/boards/solarisbank/jobs?content=true)
- [Ashby API: zenjob](https://api.ashbyhq.com/posting-api/job-board/zenjob) (nothing useful)
- [Greenhouse API: sumup](https://boards-api.greenhouse.io/v1/boards/sumup/jobs?content=true)
- [Ashby API: cosuno](https://api.ashbyhq.com/posting-api/job-board/cosuno)
- [Ashby API: almedia](https://api.ashbyhq.com/posting-api/job-board/almedia)
- [Ashby API: clickhouse](https://api.ashbyhq.com/posting-api/job-board/clickhouse)
- [Other ATS boards with no Berlin dbt role](https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true) (nothing useful)
- [ATS slugs with no board found](https://api.ashbyhq.com/posting-api/job-board/<slug>) (nothing useful)
- [Data Berlin past events (Meetup gql2)](https://www.meetup.com/data-berlin/events/?type=past)
- [Data Berlin Luma calendar](https://lu.ma/data-berlin)
- [applydata Berlin (Meetup gql2)](https://www.meetup.com/applydata-berlin/events/?type=past)
- [PyData Berlin (Meetup gql2 and Luma)](https://www.meetup.com/pydata-berlin/events/?type=past)
- [Berlin Apache Airflow Meetup (Meetup gql2)](https://www.meetup.com/berlin-apache-airflow-meetup-group/events/?type=past)
- [BEADS (Meetup gql2)](https://www.meetup.com/beads-berlin-ecosystem-for-analytics-and-data-systems/)
- [Microsoft Data & AI Berlin (Meetup gql2)](https://www.meetup.com/microsoft-data-ai-berlin/)
- [Analytics Pioneers Berlin (Meetup gql2)](https://www.meetup.com/analytics-pioneers-berlin/)
- [Berlin DataTalksClub Group (Meetup gql2)](https://www.meetup.com/berlin-datatalks-club/)
- [Berlin Apache Kafka Meetup by Confluent (Meetup gql2)](https://www.meetup.com/berlin-apache-kafka-meetup-by-confluent/)
- [Snowflake Berlin User Group (Bevy chapter 141)](https://usergroups.snowflake.com/berlin/)
- [Databricks Berlin User Group (Bevy chapter 40)](https://usergroups.databricks.com/berlin-databricks-user-group/) (nothing useful)
- [Tableau Berlin User Group (Bevy chapter 135)](https://usergroups.tableau.com/berlin-tableau-user-group/) (nothing useful)
- [GDG Berlin and GDG Cloud Berlin (Bevy 1037, 606; Meetup)](https://gdg.community.dev/gdg-berlin/) (nothing useful)
- [Berlin Microsoft Fabric User Group (Meetup gql2)](https://www.meetup.com/berlin-power-bi-user-group/) (nothing useful)
- [Other Berlin groups from groupSearch (Meetup gql2)](https://www.meetup.com/gql2#groupSearch-berlin-data) (nothing useful)
- [Team Taxfix (Medium feed)](https://medium.com/feed/taxfix)
- [idealo Tech Blog (Medium feed)](https://medium.com/feed/idealo-tech-blog)
- [Berlin Tech Blog, Kleinanzeigen & mobile.de (Medium feed)](https://medium.com/feed/berlin-tech-blog) (nothing useful)
- [Berlin Tech Blog (dev.to API)](https://dev.to/api/articles?username=berlin-tech-blog) (nothing useful)
- [Inside SumUp (Medium feed)](https://medium.com/feed/inside-sumup) (nothing useful)
- [InsideN26 (Medium feed)](https://medium.com/feed/insiden26) (nothing useful)
- [Just Eat Takeaway tech (Medium feed)](https://medium.com/feed/justeattakeaway-tech) (nothing useful)
- [Omio engineering (Medium feed)](https://medium.com/feed/omio-engineering) (nothing useful)
- [OneFootball Locker Room (Medium feed)](https://medium.com/feed/onefootball-locker-room) (nothing useful)
- [Urban Sports Club engineering (Medium feed)](https://engineering.urbansportsclub.com/feed) (nothing useful)
- [HelloFresh engineering (Medium feed)](https://engineering.hellofresh.com/feed) (nothing useful)
- [GetYourGuide careers blog](https://www.getyourguide.careers/blog)
- [dltHub blog (Atom feed)](https://dlthub.com/blog/rss.xml)
- [Tasman News & Views](https://www.tasman.ai/news)
- [Kestra blog](https://kestra.io/blogs)
- [Vinted Engineering](https://vinted.engineering/) (nothing useful)
- [Wolt tech blog](https://careers.wolt.com/en/blog/tech) (nothing useful)
- [Y42 blog](https://www.y42.com/blog) (nothing useful)
- [Choco stories](https://choco.com/us/stories) (nothing useful)
- [Bolt blog](https://bolt.eu/en/blog/) (nothing useful)
- [Kaufland e-commerce blog](https://kaufland-ecommerce.com/en/blog/) (nothing useful)
- [Trade Republic engineering (Substack feed)](https://traderepublic.substack.com/feed) (nothing useful)
- [Data Berlin newsletter (Substack feed)](https://databerlin.substack.com/feed) (nothing useful)
- [Delivery Hero careers blog](https://deliveryhero.jobs/blog/) (nothing useful)
- [dbt Labs case studies (getdbt.com sitemap)](https://www.getdbt.com/sitemap-0.xml) (nothing useful)
- [dbt Labs blog: Delivery Hero write-up](https://www.getdbt.com/blog/delivery-hero-dbt-platform-modernization)
- [dbt Summit 2026 sessions and speakers (text dump)](https://www.getdbt.com/llms-full-dbt-summit.txt)
- [PyCon DE & PyData 2026 schedule (pretalx export)](https://pretalx.com/pyconde-pydata-2026/schedule/export/schedule.json) (nothing useful)
- [Berlin Buzzwords 2026 schedule (pretalx export)](https://program.berlinbuzzwords.de/bbuzz26/schedule/export/schedule.json) (nothing useful)
- [Big Data & AI World Frankfurt (web search)](https://www.techshowfrankfurt.de/big-data-ai-world) (nothing useful)
- [Data Council and other 2027 agendas (web search)](https://www.datacouncil.ai/) (nothing useful)
- [Snowflake World Tour Berlin 2026 agenda](https://www.snowflake.com/en/world-tour/berlin/agenda/) (nothing useful)
- [Databricks Data + AI Summit 2026](https://www.databricks.com/dataaisummit) (nothing useful)
- [GitHub profile blog fields (gh api users/<login>)](https://api.github.com/users/)
- [Medium author feeds (medium.com/feed/@user)](https://medium.com/feed/)
- [Substack archive API (/api/v1/archive?sort=new&limit=12)](https://substack.com)
- [Personal site feeds](https://jakemongaya.com/rss/)
- [dev.to article API](https://dev.to/api/articles/) (nothing useful)
- [Web search: "<name>" (medium OR substack OR blog OR dev.to) <employer>](https://www.google.com/)
- [web search restricted to linkedin.com (posts and pulse)](https://www.linkedin.com/posts/)
- [per-person notes from the linkedin post search](https://www.linkedin.com/) (nothing useful)
- [dbt Developer Blog authors and community spotlights](https://github.com/dbt-labs/docs.getdbt.com/blob/current/website/blog/authors.yml) (nothing useful)
- [dev.to tag APIs and author profiles](https://dev.to/api/articles?tag=dbt&per_page=100)
- [GitHub user search (Berlin, Potsdam) and blog feeds](https://api.github.com/search/users?q=location:Berlin+dbt)
- [Medium tag feeds (dbt, analytics-engineering)](https://medium.com/feed/tag/dbt) (nothing useful)
- [Substack search and archive APIs](https://handsondata.substack.com/api/v1/archive?sort=new&limit=20) (nothing useful)
- [LinkedIn posts via web search](https://www.linkedin.com/in/katerina-arsh-911064144/)
- [Analytics Engineering Roundup, Data Engineering Weekly, Data Berlin issues](https://www.dataengineeringweekly.com/)
- [Zalando engineering blog (Atom feed)](https://engineering.zalando.com/atom.xml)
- [Scout24 Medium feed](https://scout24.medium.com/feed)
- [Bolt Labs, Bruin and Cognee blog feeds](https://getbruin.com/rss.xml) (nothing useful)

</details>
<!-- companies:end -->

## 4. Key leads

- **First-time speakers (tier 1):**
  - **Danny Burleigh and Lennart Scharmann (GetYourGuide):** the analytics harness for AI.
  - **David Förster and Max Rieger (idealo):** data contracts.
  - **Nélson Rangel (OneFootball):** dbt models for engineering release metrics.
  - **Hiba Jamal (dltHub):** dlt with dbt's semantic layer.
- **People's own writing (2026-12):**
  - **Jake Mongaya (SumUp):** [why a data mesh turns into a mess](https://jakemongaya.com/when-data-mesh-become-as-mess/), and [too many dbt models](https://jakemongaya.com/the-many-data-problem-is-your-company-struggling-with-too-much-data/).
  - **Jimmy Pang:** [ranking data assets by business value](https://jimmypang.substack.com/p/stop-calling-everything-p0-how-to), and [AI analysis on a semantic layer](https://jimmypang.substack.com/p/we-need-to-talk-more-about-vibe-analytics).
  - **Christian Richter (freelance, first-time speaker):** [an MCP server over a 31-million-row dbt warehouse](https://dev.to/crichter/building-an-mcp-server-on-31-million-rows-of-financial-data-1p8f).
  - **Victoria Perez Mola (dbt Labs):** [documenting dbt projects](https://medium.com/@victoriapm/5-tips-to-start-documenting-your-dbt-projects-1f6ea6e55a54), with CI checking the docs.
- **New first-time speakers (2026-12, tier 1):**
  - **Dinara Assylkhanova and Marianna Melo Dobal (GetYourGuide):** [conversational analytics](https://www.getyourguide.careers/posts/ask-a-data-question-trust-the-answer-how-getyourguide-built-conversational-analytics).
  - **Anna Barnett, Ashwith Kottary and Pablo Benavides (Taxfix):** [AI data agents built on the dbt docs](https://medium.com/taxfix/from-one-data-agent-to-a-team-of-specialists-the-story-of-ava-9c90e2c29ae2).
  - **Martin-Pierre Roset (Kestra):** [dbt artifacts in Kestra](https://kestra.io/blogs/usage-billing-dbt-duckdb-artifacts).
  - **dltHub:** Matthaus Krzykowski, Elisabeth Reitmayr, Thierry Jean and Roshni Melwani, on the [dbt Core on dltHub launch](https://dlthub.com/blog) and AI data platforms.
- **First-time speakers (tier 2, older or undated posts):** Fabian Bücheler and Shaurya Sood (GetYourGuide) on Cosmos and dbt on Databricks; Akash Ganguly (HelloFresh); Dolf ter Hofsté (Taxfix); Breno Costa and Steven Xu (Delivery Hero).
- **Anchor speakers:**
  - **Giovanni Corsetti Silva (GetYourGuide)**
  - **Waqas Shahid and Uttpesh Vyas (Delivery Hero)**
  - **Alexander Novikov (Enpal)**
  - **Andre Wagner (Taxfix)**
- **From Data Berlin, relevant to a dbt meetup:**
  - **Michael Gabriel (Enpal):** warehouse adoption from 50 to 650 users.
  - **Aleksandr Zolotukhin and Paula Urrialde (JustWatch):** Lightdash, and AI in BI.
  - **Hamzah Chaudhary (Lightdash):** semantic layer to AI analyst.
  - **Scout24's data platform team.**
  - **Adedeji Rodemade (Adsquare):** analytics engineering at scale.
  - **Christian Hiroz and Tadej Štajner (SumUp):** a self-service platform and SumUp's data lake.
  - **Divya Bokaria (Zattoo):** a self-service analytics culture.
- **Connectors:**
  - **Francesco "mucio" Mucio:** runs Data Berlin.
  - **PyLadies Berlin co-lead and WiBD Berlin founder:** routes to women speakers.
- **Topics:** the most common are dbt migration & adoption, orchestration & ci/cd, performance & scale and analytics engineering. With Data Berlin added, `genai & llm` is now the most frequent topic.

## 5. Before outreach

- [ ] **Filter Data Berlin speakers** by tier 2 and topics. They are Berlin data practitioners, not dbt speakers.
- [ ] **Open the job ad** before calling dbt core for a company. Board tags come from automatic extraction.
- [ ] **Check event dates on the event page.** Luma and meetup.com can differ, for example Oct 14 vs Oct 16, 2025.
- [ ] **Check same-name people** against company or role. There are several people called Steven Xu, and 2 Breno Costas at Delivery Hero.
- [ ] **Normalise name variants** when matching, for example "Francesco 'mucio' Mucio" vs "Francesco Mucio".
- [ ] **Check stale roles:** Max Rieger moved to 7NXT and Nuno Capeta to Kariisma. Alexander Novikov's headline no longer says Enpal. Angelita Frozza Sanches is now Head of Core Data Platform at Scout24.
- [ ] **Check the 2026-12 job moves:** Lucas Silbernagel is now at dbt Labs, Sana Shah at DEMICON, and Anastasiia Stefanska is Team Lead Data at TUI.
- [ ] **Check the dltHub leads for earlier talks.** Matthaus Krzykowski and Elisabeth Reitmayr lead dltHub, so they may have spoken before. No talk is on record yet.
- [ ] **Decide on two unmatched profiles.** "Roshni M. - dltHub" shows only an initial. Daniel Schmidt's mohrstade profile is in `rejected_matches.json` for the Düsseldorf file, although his Analytics Pioneers talk now ties it to him.
- [ ] **Lukas Rieder, founder of Parlant,** may be the freelance data engineer of the same name on file. Nothing ties them, so his Parlant evidence is not in the file.
- [ ] **Remember who lives elsewhere:** Silja Märdla (Tallinn), Aman Gupta (Mumbai), Faysal Rehmat (New York), Torsten Glunde (Hannover region) and Emanuele Celoria (Turin) spoke at Berlin events. Michal Vilimek and Jakub Zitny (Prague), Patrick Oliver Mohr (Munich) and Hrishi Olickel (San Francisco / Singapore) are elsewhere too. A search result puts Juan Manuel Perafan in Utrecht, unverified.
- [ ] **Check tier-1 first-time speakers raised by the rule,** in case a post doesn't mention dbt. The 4 Zalando authors added in 2026-12 wrote about streaming, data sharing, ingestion and ad experiments, not dbt, and Zalando uses a different stack.
- [ ] **Check the locations a page stated in 2026-12:** M. Waqas Shahid's sessionize page says Zürich. Linda Mohamed's dev.to and sessionize pages say Vienna, but this is not applied. A LinkedIn result names Bringg as Ceren Saritoprak Gundogdu's employer, while the file says diconium. Katerina Arsh is placed in Berlin by a course she taught in person at TU Berlin.
- [ ] **Treat Vinted people as backup speakers.** They are flagged `internal_vinted: true`.
- [ ] **Note labelled dbt Labs and Fivetran staff** in the cockpit.
- [ ] **Run the line-up balance check** in [event-planning-template.md](../../planning/berlin/event-planning-template.md).

## 6. Next run

- **Sources to try first:**
  - **Data Berlin job board:** add new roles from [databerlin.net/skills/dbt](https://databerlin.net/skills/dbt) and set `last_seen` on roles still listed.
  - **Data Berlin events:** new line-ups on [Luma](https://lu.ma/data-berlin) and [meetup.com](https://www.meetup.com/data-berlin/events/?type=past). Give their talks a `content_id` of `databerlin-<date>-<slug>`.
  - **Blogs:** re-scan `sources.company_blogs_scanned` and the dbt Labs case studies for Berlin companies.
  - **Conferences:** dbt Summit and Coalesce, Databricks Data + AI Summit, Berlin Buzzwords, PyCon DE & PyData and the applydata meetup.
  - **Women-in-data events:** new PyLadies Berlin, Women in Big Data Berlin and AWS Women's User Group Berlin events, and the Women on Snowflake past events, which need a browser to load more than four. Check whether the Women+ in Data/AI Festival returns in 2026.
  - **Links:** replace `overview_page` links with direct links.
  - **People's own writing:** re-read the channels in `profile_urls` (`medium`, `substack`, `website`), and the Zalando engineering blog. LinkedIn results described recent posts on AI analytics and semantic layers by Marina Ariamnova, Michael Gabriel, Marielle Dado, Angelita Frozza Sanches and Paula Urrialde, but showed no post link. Look those up while logged in.
- **People to locate:**
  - **Unknown locations:** 93 people, 44 of them in tier 1, tier 2 or connector. Work in tier order, with past chapter speakers first within a tier.
  - **LinkedIn:** search tier 1–2 people with `linkedin_confidence` of not_searched or low, and re-check medium ones.
  - **Notes:** re-check people with notes like "verify" or "may have left".
- **Prompt:** use the [central replication prompt](../../research/README.md#9-replication-prompt) with folder `berlin_planning`, chapter "Berlin dbt Meetup", enriched file `enriched/berlin-dbt-meetup.json` and region "Berlin metro, including commuter towns within about an hour such as Potsdam". Add: "Fetch databerlin.net/skills/dbt with source 'Data Berlin job board'; check Data Berlin on Luma and meetup.com; check Berlin Buzzwords, PyCon DE & PyData and applydata."

## Change log

| Date | Version | Change |
|---|---|---|
| 2026-09-23 | 1 | First search: 43 companies, 49 people, 54 content items tagged with topics. LinkedIn URLs found for 41 people. Cross-referenced with 15 past Berlin meetups (9 people had already spoken). |
| 2026-09-23 | 2 | Restructured to the Lithuania layout (companies → people → speaker_evidence). Added `job_postings`, `watchlist`, `meetup_fit`, `level`, `past_meetups`, `sources` and `community_channels`. |
| 2026-09-23 | 3 | **Data Berlin added:** 79 talk records (72 unique talks) from 26 Data Berlin meetups and 3 partner events, May 2023 – Sep 2026, bringing in 75 new people. 25 of them are tier 2; 22 have LinkedIn profiles, found by searching those 25. Also 89 dbt roles at 70 companies from `databerlin.net/skills/dbt`. **Standardised with Lithuania:** file renamed from `berlin_speaker_candidates.json` to `berlin_dbt_companies.json`. Shared schema v1 with identical keys, `field_definitions` and `counts`. Renamed `berlin_presence` → `local_presence`, `berlin_based` → `based_in_region`, `past_berlin_meetup_talks` → `past_chapter_talks`. Totals: 144 companies, 124 people, 98 job postings. |
| 2026-09-23 | 4 | Shared schema v2 adds `lead_type` (proven_speaker / emerging_voice / featured / no_public_content). 8 emerging voices raised in priority: 4 to tier 1 (David Förster, Max Rieger, Nélson Rangel, Hiba Jamal) and 4 to tier 2 (Danny Burleigh and Lennart Scharmann were already tier 1). Split: 99 proven speakers, 16 emerging voices, 6 featured, 3 with no public content. |
| 2026-09-23 | 5 | Shared schema v3 adds `pronouns` (self-stated only, never inferred) and `sourced_via`. **Women-in-data sourcing (Step 2b):** 28 new people from PyLadies Berlin, Women in Big Data Berlin, Women Techmakers Berlin, the Women+ in Data/AI Festival, AWS Women's User Group, WomenTech Network and WiMLDS, plus new evidence for Katharine Jarmul. 3 people have self-stated pronouns. Added a line-up balance check to the outreach order and to `event-planning-template.md`. Totals: 156 companies, 152 people. Lithuania and Kuala Lumpur moved to schema v3 too (schema-only change). Backup: `berlin_dbt_companies.v4.json`. |
| 2026-10-01 | 6 | Location pass and LinkedIn pass, by the evidence rules in `../research/README.md`. Public pages placed 38 people: Meetup host and RSVP lists tied to the person, and recent in-person talks at Data Berlin and other Berlin events by people whose employer has a Berlin office. LinkedIn search results placed 9 more. Of the 47 placed, 42 are in Berlin and 5 elsewhere. 53 people are still unknown. |
| 2026-10-01 | 7 | Women-in-data pass from Meetup data and the Women on Snowflake user group page. 13 people added: 7 speakers from PyLadies Berlin, Women in Big Data Berlin and AWS Women's User Group Berlin, plus 6 organisers as connectors. Anastasiia Stefanska gained a talk. R-Ladies Berlin and Berlin WiMLDS are inactive, and the Women+ in Data/AI Festival is paused in 2025. |
| 2026-10-01 | 8 | Company pass from Data Berlin, open job boards (Greenhouse, Lever, Ashby, arbeitnow), HN Who is hiring, dbt Labs case studies and meetup line-ups. 11 companies added, for 168. 4 of them have a strong dbt signal: Superchat, Yazio, Flinn and Good Hood (nebenan.de). 8 companies raised to strong: SumUp, diconium, FlixMobility, Alpaca, PERGOLUX, Cosuno, Octopus Energy Group and Ratepay. People are unchanged. |
| 2026-12-28 | 9 | Job ad pass: 74 new roles from the Data Berlin board and 1 from Taktile's board, 40 new companies (13 strong), Finn raised to strong, and `last_seen` set on 14 roles still listed. This was the first assembler run on the hand-built file, so it added the 18 past chapter speakers who were not yet people. |
| 2026-12-28 | 10 | Meetup line-ups from 15 September to 28 December 2026: Data Berlin, applydata, PyData, Airflow, BEADS, Microsoft Data & AI, Kafka, Analytics Pioneers, DataTalks.Club and 4 women-in-data communities. 57 new people, 7 new connectors, and new talks for 6 people on file. |
| 2026-12-28 | 11 | Blog and conference pass: the 24 recorded blogs re-scanned (6 had new posts) and dbt Summit 2026, giving 14 new first-time speakers. Profile passes: 7 Meetup profiles, 7 links from event and speaker pages, 10 GitHub profiles, 3 profiles copied from other cities and 23 LinkedIn profiles from search. 11 locations placed. **Lesson:** Meetup's `gql2` now needs the header `apollographql-client-name: nextjs-web`. Without it the research scripts silently found nobody. |
| 2026-12-29 | 12 | People's own writing: personal sites, Medium and Substack of 129 tier 1, tier 2 and connector people. 11 posts from 6 people. M. Waqas Shahid placed in Zürich from his own speaker page. |
| 2026-12-29 | 13 | LinkedIn posts of the 98 people with a profile on file, matched by profile slug: 3 posts. |
| 2026-12-29 | 14 | New writers from newsletters, dev.to and GitHub: 6 people, including 4 Zalando engineering-blog authors. **Lesson:** own channels are rare in Berlin, and curated newsletters find company blogs that a company list misses. |
