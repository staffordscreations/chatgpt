# Public Safety Data Sources

| Provider | Endpoint | Licence / Terms | Rate Limits |
| --- | --- | --- | --- |
| FBI Crime Data API | https://api.usa.gov/crime/fbi/sapi/ | [Terms of use](https://crime-data-explorer.fr.cloud.gov/pages/downloads-and-docs) permit non-commercial reuse with attribution. | Anonymous access limited to 5 requests per second and 5000 per day. API keys available for higher quotas. |
| City of San Francisco News RSS | https://sf.gov/news/feed | Content released under [City Website Terms of Use](https://sf.gov/terms-use) allowing redistribution with attribution. | RSS polling recommended at most once every 15 minutes. |
| Chicago Police CLEARMap RSS | https://home.chicagopolice.org/category/news/feed/ | Follows [City of Chicago Open Data Terms](https://www.chicago.gov/city/en/narr/foia/open_data_termsofuse.html). | RSS polling recommended at most once every 15 minutes. |
| Washington D.C. Courts Case Search | https://www.dccourts.gov/superior-court/cases-online | Public domain docket entries with acknowledgement of [DC Courts terms](https://www.dccourts.gov/terms). | Automated access limited to 60 requests per minute. |
| PACER Case Locator | https://pcl.uscourts.gov/pcl/index.jsf | Requires subscription, governed by [PACER Terms of Use](https://www.pacer.gov/documents/termsofuse.pdf). | Enforces per-user throttling (approx. 3600 requests per hour). |
| data.gov Justice datasets | https://catalog.data.gov/dataset | Datasets generally released under Creative Commons Zero (CC0) unless noted. | Varies by hosting agency; typical API throttles at ~1000 requests per hour. |

> **Note:** Always review the latest provider documentation before automated harvesting. Retain attribution metadata inside the `raw` payload for auditability.
