from layout import *
init()
cover()
head('BOARD RECOMMENDATION','Test the partnership before buying Giantec')
para('**Decline the RMB 97.20 offer.** Authorize a six-week comparison of joint and independent product qualification. Give management no authority to bid. The purchase price assumes access to memory-module customers who have yet to confirm that ownership would change their buying decisions.')
para('GigaDevice already designs power-management chips. Giantec brings engineering experience and established relationships with module makers. The central question is whether a customer would approve a specific GigaDevice chip earlier, or buy more of it, if GigaDevice owned Giantec. A partner that already sells a competing chip could resist the change. [1–5]')
label('Table 1     What the proposed price requires')
tab([2.25,1.06,3.16],"""Measure|RMB bn|Meaning
Offer for all shares|15.518|RMB 97.20 per Giantec share
Premium over the close|2.586|20% above the December 15 close of RMB 81
Gap to target DCF|8.274|Cost if every yuan delivered is worth par
Required net synergy|5.788|Half cash and fixed shares at base values
Modeled net synergy|−0.071|Costs included, no unverified gains credited
Buyer shareholder loss|5.581|After sharing the effects with new holders""",left=(0,2),hi=(4,))
note('The issue price is fixed at RMB 221.32. The base discounted cash flow (DCF) estimates are RMB 150.39 for GigaDevice and RMB 45.37 for Giantec. The three gaps answer different questions. [1, 2, 6–9]')
sub('When the decision could change')
para('With no verified gains, the buyer’s break-even quote is **RMB 53.50**. Even assigning a quarter of global companion-chip sales to genuinely new orders at a 30% cash margin lifts it only to **RMB 65.16**. Neither amount is a recommended bid. At an assumed seller floor of RMB 81, the base valuations leave no mutually acceptable price under either case.')
para('If Giantec is worth RMB 79.67 and the stretch orders materialize, a half-cash bid gives the buyer RMB 1.12 billion and sellers RMB 81.98 per share. Keeping six months of operating cash leaves a RMB 1.60 billion shortfall. Even the lowest cash share sellers would accept in this case needs RMB 1.08 billion in financing. No lender has committed funds.')
note('All terms are hypothetical. Amounts in tables are RMB millions unless marked otherwise. Per-share amounts are in RMB. Figures are calculated before rounding. Numbered references are on pages 21–22.')
head('I     /     INDUSTRY AND COMPETITION','A new socket creates a qualification race')
para('A notebook manufacturer that replaces soldered memory with a removable LPCAMM2 module changes the component list. In Giantec’s example, each module adds a DDR5 serial presence detect (SPD) device. The SPD stores information the system needs to configure its memory. A separate power management integrated circuit (PMIC) regulates the power supply. The module maker can qualify the two parts separately. [2, 4, 5]')
sub('Who controls the order?')
para('Chip designers specify the parts and contract with foundries and packaging specialists. A module maker then assembles the components and validates the design with the computer brand. A distributor can introduce a supplier, while the brand or module maker still controls the approved list. A test delay that misses the board design freeze can cost an entire product cycle. A faster test with the same shipment date has no timing value.')
label('Table 2     Three platforms and the evidence needed to sell into them')
tab([1.37,2.39,2.71],"""Platform|Product evidence|Commercial test
Client CUDIMM and CSODIMM|GigaDevice lists a 5120-class PMIC. Rambus positions its 5120 for these modules.|Start here. Match the exact part, board revision, test lab and customer approval date.
LPCAMM2|Micron shipped this format for a Lenovo workstation. Rambus lists a different PMIC, the 5200.|Ask for the compatible power device. The reference design identifies no win for either party.
Server RDIMM|The DDR5 configuration described by Montage uses an SPD, a PMIC and two temperature sensors.|Run a separate server test. A notebook approval has no demonstrated value here.""",left=(0,1,2),size=11)
note('Sources [2–5]. Product catalogs identify possible parts. Their live versions cannot establish historical customer approval on the valuation date.')
sub('The competitive response')
para('Renesas offers client power, clock and SPD devices together. Rambus also markets a chipset, and Montage supplies client PMICs alongside SPD products. A bundle may save engineering time for the customer, but it also gives established rivals a reason to discount or defend their positions. We therefore value a specific design win only after deducting price concessions and any lost business. [3–5]')
head('I     /     INDUSTRY AND COMPETITION','Two firms with different earnings risks')
label('Table 3     Reported financial performance')
tab([2.45,1,1,1,1],"""RMB million|Buyer 2025|Buyer 9M26|Target 2025|Target 9M26
Revenue|9,203.5|20,297.4|1,221.3|1,052.6
Attributable net income|1,648.0|11,065.7|363.6|486.0
Operating cash flow|2,128.5|10,124.1|399.1|129.3
Revenue growth, year on year|25.1%|197.1%|18.8%|12.8%""")
note('GigaDevice is the buyer and Giantec the target. Nine-month figures compare with the corresponding prior-year period. Annual and interim levels cover different lengths of time. [1, 2]')
sub('GigaDevice • 603986.SH')
para('Chair Zhu Yiming and general manager He Wei lead a fabless business selling memory, microcontrollers, sensors and analog products. In 2025, distributors accounted for about 91% of sales. Customers registered in mainland China accounted for RMB 2.79 billion and those in Hong Kong for RMB 4.32 billion. Registration tells us little about where the final device was used. [1]')
para('In the first half of 2026, memory generated 85% of revenue and earned a 67.57% gross margin. Analog products, including power management, represented just 1.65% of sales. A strong memory cycle improves the ability to pay. It provides limited evidence about the demand for an individual power device. [1]')
sub('Giantec • 688123.SH')
para('Giantec sells memory devices for modules, automotive, industrial and consumer applications, as well as motor drivers and near-field communication products. In 2025 it reported RMB 568 million of domestic sales and RMB 654 million overseas. Direct sales represented 49% of revenue. SPD products across generations accounted for 39%, leaving most of the business outside the immediate rationale. [2, 3]')
para('Nine-month attributable earnings rose 51.94%, aided by gains on the SJ Semiconductor holding. Earnings excluding nonrecurring items fell 18.79% to RMB 233.8 million. Inventory purchases helped reduce operating cash flow by 57.24%. We retain share-based compensation as an expense, forecast operating profit separately and revalue the investment once. [2, 10]')
head('II     /     TARGET SELECTION','What would control actually buy?')
para('This would be primarily a horizontal combination of chip designers, with an opportunity to sell complementary products. Both have SPD offerings. Bringing engineers under one budget could help resolve a conflict over scarce lab capacity. It would not give GigaDevice the power to waive a customer’s tests. [1–5]')
label('Table 4     Alternatives ranked by priority for investigation')
tab([1.61,2.35,2.5],"""Route|Benefit to test|Cost or reason to stop
1   Giantec pilot|Pair experienced SPD engineers with one GigaDevice PMIC team.|Pay only for agreed engineering work. Require a matched solo schedule.
2   Direct work with Montage|Obtain a defined license or a route to market for a particular design.|Montage supplies a competing PMIC. Obtain written economics first.
3   Minority stake|Secure engineering commitments and governance rights if a contract fails.|Deduct the investment. Include dividends and exit proceeds, and test whether rights suffice.
4   Full Giantec purchase|Coordinate staff, budgets and overlapping designs across both firms.|RMB 15.52bn at the proposed price. Prove that smaller commitments leave material value unrealized.
Benchmark    Rambus|Compare a complete product suite and platform coverage.|No evidence of a business for sale. No acquisition price assumed.""",left=(0,1,2),size=11)
note('Independent development remains available throughout. The ranking measures what to investigate first. Prices and availability of licenses, minority stakes and rival assets remain unknown.')
sub('Why the channel could disappear')
para('Giantec and Montage share costs and gross profit on jointly developed DDR5 SPD products. Each retains independently developed intellectual property. Montage names Giantec as a supplier. Giantec separately reports reciprocal exclusivity on certain products with Customer A, responsible for 37.2% of 2025 sales. An entitlement to sell directly on some programs can coexist with a restriction on others. [3, 4]')
para('The anonymous customer and supplier figures differ by 3.87% in 2023 and 1.82% in 2024. We cannot equate these parties or extend one contract across the portfolio. Require product schedules, change-of-control consents, profit shares and rights to use test results before crediting cross-sales.')
head('III     /     STANDALONE VALUATION','Separating operations from investments')
para('We start with the September balance sheets, estimate the fourth quarter separately and forecast 2027–2031 in nominal RMB. Following FIN 535 Lectures 6 and 7, we value each business at its own risk and then add the value created by common ownership. [20]')
label('Table 5     Assumptions for the two base cases')
tab([3.33,1.57,1.57],"""Input|GigaDevice|Giantec
2026 estimated revenue|29,029|1,503
Operating cash as a share of sales|15%|10%
2031 working capital as a share of sales|21%|34%
2031 R&D / selling and administration|10% / 8.5%|17% / 9.5%
2031 depreciation / capital spending to sales|2.5% / 5.0%|2.8% / 4.3%
Effective operating tax rate|12%|12%
Operating beta / cost of capital|1.903 / 11.14%|2.023 / 11.75%
Perpetual growth / return on invested capital|2.5% / 16%|2.5% / 18%""",hi=(7,))
note('Group estimates based on [1–3, 7–11]. Working capital includes notes and trade receivables, advances and inventory less trade payables and contract liabilities. Operating cash is held separately.')
sub('What the discount rates assume')
para('With little debt, we approximate the weighted average cost of capital (WACC) by the cost of equity. We use a 1.4925% ten-year government yield and a 5.07% China equity risk premium that includes country risk. This combines a domestic yield with an international estimate. The result is sensitive to the chosen beta. [7–9]')
para('For GigaDevice we use five years of weekly returns for two memory peers, reducing the influence of its large equity holding. For Giantec we strip investment exposure from its own two-year daily beta and move the resulting 3.046 halfway toward one. This judgment limits the weight of recent volatility. Page 18 tests different rates and shows how to reproduce the valuation.')
sub('Cash flow discipline')
para('Free cash flow to the firm (FCFF) equals after-tax operating profit plus depreciation and amortization, less capital spending and increases in working capital and operating cash. In perpetuity, the reinvestment rate equals growth divided by return on invested capital.')

def forecast(buyer):
    firm='GigaDevice' if buyer else 'Giantec'
    data=[z for z in annual if z[:2]==[firm,'Base']]
    def nd(f):return f'{f:,.0f}'.replace('-','−') if buyer else f'{f:,.1f}'.replace('-','−')
    rows=[['Year','Sales','EBIT','NOPAT','D&A','Capex','Δ funds','FCFF']]
    for z in data:rows.append([str(z[2])]+[nd(j) for j in z[3:-1]])
    tab([.57,1,.89,.91,.66,.78,.8,.86],rows,hi=(5,))
def cases(buyer):
    firm='GigaDevice' if buyer else 'Giantec'
    xs=[['Case','2031 sales','Memory GM','Op. EV','Equity','Per share']]
    for case in names:
        v,ev,*_=op[firm,case]()
        gm=(float(series[firm,case][-1]['存储毛利率']) if buyer else {'Downside':.55,'Base':.602,'Upside':.65}[case])
        xs.append([case,f"{num(series[firm,case][-1],'收入'):,.0f}",f'{gm:.2%}',f'{ev:,.0f}',f'{v*(A if buyer else T):,.0f}',f'{v:.2f}'])
    tab([1.12,1.1,1.24,1.04,1.04,.93],xs,hi=(2,))
head('III     /     STANDALONE VALUATION','GigaDevice depends on the memory cycle')
para('We hold Q4 sales at Q3’s RMB 8.73 billion using the first-half product mix. Memory sales then fall 10% and 3% before growing 6%, 5% and 4%. Microcontroller and analog sales grow 8% and 10% annually. [1]')
para('Memory gross margin falls from an assumed 70% in Q4 to 57.33% in 2027 and 39.63% in 2031, the sales-weighted 2021–2025 mean. The low and high cases use that period’s extremes. A durable shift in product mix could break this pattern. [1, 11]')
label('Table 6     GigaDevice base operating forecast')
forecast(True)
note('NOPAT is net operating profit after tax. D&A is depreciation and amortization. Δ funds includes changes in operating cash and working capital. A 2027 release of funds raises cash flow even as revenue falls.')
label('Table 7     GigaDevice values on December 15, 2026')
cases(True)
note('GM is gross margin. Operating enterprise value (EV) excludes investments. Scenarios also vary sales, spending and terminal assumptions.')
sub('The value of the shares being offered')
para('The CXMT investment alone contributes RMB 34.80 billion after two separate 10% deductions from market value for lockup and tax risk. A 10-point change in either moves value by RMB 6.18 per share. Replacing the entire equity-investment line may omit smaller interests. [1, 6, 11]')
para('Excluding known treasury shares raises the estimate to RMB 151.27. The issue price is RMB 221.32. The more a share is worth intrinsically, the more existing holders give up in the exchange.')
head('III     /     STANDALONE VALUATION','What would make Giantec worth RMB 97.20?')
para('We estimate fourth-quarter sales of RMB 451 million, flat sequentially. Module components grow 22%, 18%, 13%, 9% and 6% over the next five years. Automotive and industrial growth slows from 24% to 8%. Consumer and general-purpose products grow 5.5% a year, and motor drivers and other products grow 5%. These gains are available to Giantec on its own. [2, 3]')
label('Table 8     Giantec base operating forecast')
forecast(False)
note('Working capital falls from 38% to 34% of sales by 2031. Definitions follow Table 6.')
label('Table 9     Giantec values on December 15, 2026')
cases(False)
note('Terminal growth is 1.5%, 2.5% and 3%, paired with returns on invested capital of 12%, 18% and 24%. All cases use an 11.75% discount rate.')
sub('Testing the market’s growth assumption')
para('Giantec estimates it earned over 40% of global DDR5 SPD revenue in 2025. At 40% of the cited 2030 market forecast of USD 505.6 million, the business would generate RMB 1.36 billion. Our upside module forecast of RMB 1.84 billion needs another RMB 480 million from other products or higher share. [3, 7]')
para('At base operating assumptions the RMB 81 close implies a 7.06% discount rate. The proposed price implies 6.21%. Alternatively, holding the base rate and margin paths fixed, raising each segment’s growth by 29.53 points each year produces 40.88% compound annual sales growth and 2031 revenue of RMB 8.34 billion to reach RMB 97.20.')
para('The upside case reaches the offer at a 10.09% discount rate. This requires both sustained operating gains and lower risk. Counting the same growth as synergy would overstate value.')
head('III     /     STANDALONE VALUATION','Trading peers and acquisition precedents')
para('Beijing Ingenic and Puya overlap with GigaDevice in specialty memory or microcontrollers. Both earn higher underlying margins than Giantec. They help test the scale of the forecast, although neither replicates the target’s profit-sharing contracts. [1–3, 8, 9]')
label('Table 10     Public companies at December 15 prices')
tab([1.36,.95,1.02,1.08,1,1.06],"""Issuer|TTM sales|Core margin|Adj. EV|EV / sales|EV / core
GigaDevice|22,669|50.98%|84,423|3.72×|7.31×
Ingenic|8,407|36.08%|36,705|4.37×|12.10×
Puya|7,896|38.56%|28,338|3.59×|9.31×
Giantec|1,341|22.47%|11,055|8.24×|36.69×""",hi=(4,))
note('TTM covers the twelve months to September 2026. Core profit excludes investment gains, financing and impairments. Adjusted EV deducts cash equivalents and four book investment lines from market equity plus debt and minority interests. The buyer’s A and H shares are priced separately. [6–9]')
para('Applying the three other issuers’ multiples and adding back Giantec’s comparable RMB 1,877 million net assets outside operations gives **RMB 41.91–48.44** per share on sales and **RMB 25.55–34.60** on core profit. The DCF lies inside the sales range but anticipates better margins. The offer requires further improvement beyond this cross-check.')
label('Table 11     Equity consideration relative to historical sales')
tab([1.92,1.08,1.24,1.04,1.19],"""Transaction|Price|Sales basis|Price / sales|Cash share
Silead, 2019|1,700|447.7|3.80×|15.00%
ISSI parent, 2020|7,200|2,877.2|2.50×|22.44%
Giantec, proposed|15,518|1,221.3|12.71×|50.00%""",hi=(3,))
note('Silead uses 2017 sales in the transaction summary. For Ingenic’s purchase of Beijing Xicheng and Shanghai Chengyu, 2018 pro forma revenue less existing revenue proxies for sales acquired. Giantec uses 2025 actuals. These ratios use equity prices and cannot be mixed with Table 10 EV ratios. [1, 2, 12, 13]')
para('Using Giantec’s more recent trailing sales still yields 11.57×. These deals differ in product, cycle and balance sheet. Silead also left substantial goodwill, of which about 69% had been impaired by June 2026. That history supports checking customer retention and technology rights before paying for forecasts. It provides no direct estimate of the return on this deal. [1]')
head('IV     /     THE OFFER','The premium changes with the price window')
para('The proposal covers 159,653,694 issued Giantec shares following the November vesting. Multiplying the December 15 close by 1.20 produces RMB 97.20 per share. The offer values equity at RMB 15.518 billion, versus a reference capitalization of RMB 12.932 billion. There is no actual announcement date for this exercise. [2, 6, 8]')
label('Figure 1     Giantec closing prices over the last 120 trading days (RMB)')
chart('price')
note('Unadjusted prices through December 15. The dashed line is the hypothetical offer. In the last 60 sessions, 33 closes exceeded the offer. In the most recent 20, none did. [6, 8]')
label('Table 12     A single price viewed through four windows')
tab([1.18,1.21,1.32,1.28,1.48],"""Sessions|Mean close|Vs. mean|VWAP|Vs. VWAP
20|80.51|+20.74%|80.91|+20.13%
30|85.31|+13.94%|85.94|+13.10%
60|109.59|−11.30%|112.81|−13.83%
120|129.29|−24.82%|139.10|−30.12%""")
note('Volume-weighted average price (VWAP) equals aggregate traded value divided by shares traded. Premiums are calculated on unrounded prices. All windows include December 15.')
sub('How to use a precedent premium')
para('Infineon’s 2019 Cypress announcement quoted a 46% premium to the 30-day VWAP before sale reports. Our offer clears the same window length by 13.10%, with different information, assets and payment terms. A seller might emphasize a longer window after the decline. Agree on a benchmark before negotiation and update both share prices together. No historical premium enters the DCF as an added benefit. [21]')

head('IV     /     THE OFFER','How much is one year of earlier sales worth?')
para('Assume for the moment that both shares trade at fair value. The buyer must recover the RMB 2,586 million premium from cash it could not earn through the best feasible alternative. A run of five new annual payments has a very different value from collecting the same five payments one year earlier.')
label('Table 13     One customer paying RMB 100 million annually')
tab([2.09]+[.73]*6,"""Cash receipts|2027|2028|2029|2030|2031|2032
Acquisition|100|100|100|100|100|0
Partnership, one year later|0|100|100|100|100|100
Difference|100|0|0|0|0|−100""",hi=(3,))
note('Illustration with equal annual net cash flows. At 10%, the five acquisition receipts are worth RMB 377.50 million on December 15, 2026. Accelerating them adds only RMB 34.32 million.')
para('Delaying all receipts by one year divides their value by 1.10. Acceleration therefore adds one eleventh of the earlier value. At December 15, five annual payments must each bring RMB 685.14 million of new net cash, or RMB 7.54 billion if timing is the sole gain. Valuing the new cash flows 16 days later, on December 31, lowers the first threshold to RMB 682.28 million.')
label('Table 14     A deliberately broad market for the timing test')
tab([2.07,.88,.88,.88,.88,.88],"""Companion chips|2027|2028|2029|2030|2031
Global sales, USD m|688.5|726.7|793.9|923.0|923.0
Global sales, RMB m|4,617|4,874|5,324|6,190|6,190
PV at December 15|4,180|4,011|3,984|4,210|3,828""")
note('Montage’s prospectus reproduces a Frost & Sullivan forecast covering SPD, temperature sensors and PMICs. We hold 2031 flat at 2030 sales, use RMB 6.7066 per USD and discount year-end receipts at 10%. [4, 7]')
sub('An upper bound for this timing claim')
para('The revenue stream is worth RMB 20.21 billion today. Even if the buyer captured every sale worldwide, converted each yuan to free cash and accelerated all receipts by one year, it would create **RMB 1.84 billion**. This falls short of the RMB 2.59 billion market premium before expenses. The bound applies to this basket and one year of lead time. It leaves open genuinely new business, other products or a different standalone value.')
head('IV     /     THE OFFER','Which gains belong to the acquisition?')
para('For each platform, multiply eligible units by win probability and after-tax cash per unit. Allow for distributor compensation, lost margins on displaced products, continuing engineering, investment and working capital. Compare the whole acquisition program with the best feasible alternative. The public record establishes no PMIC order conditional on ownership, so the underwriting case credits no incremental orders or savings.')
sub('Costs that survive even if sales disappoint')
para('The smaller 2025 costs in four matched categories total RMB 33.26 million. Sales services, administrative services, office costs and outsourced development contribute RMB 3.89m, 3.70m, 8.32m and 17.34m. Eliminating 25% at a 15% tax rate, with half realized in year one, saves RMB 23.48 million in present value over five years. Vendor contracts remain unverified. [1, 2]')
para('We allow RMB 42 million for advisers, based on the Silead funding plan, plus RMB 29.27 million in retention awards, one quarter of Giantec’s 2025 R&D wages. These are assumptions. Migration, license amendments and exit penalties could increase the bill. [2, 12]')
label('Table 15     Incremental present value over the alternative')
tab([2.45,1.11,1,1,1],"""Case|Order gain|Savings|Outlay|Net value
Costs only|0.0|0.0|71.3|−71.3
Savings only|0.0|23.5|71.3|−47.8
Same orders a year earlier|36.8|23.5|71.3|−11.0
Half new, half earlier|220.5|23.5|71.3|172.7
Same mix, acquisition delayed|183.8|23.5|71.3|136.0
Acquisition loses channel|−367.5|0.0|71.3|−438.8
Stretch, all orders new|1,516.0|47.0|71.3|1,491.7""",hi=(1,7))
note('Assume 10% of Table 14 sales and a 20% margin. The partnership wins all orders one year later in the timing and lost-channel cases, half in both mixed cases. Channel loss leaves the buyer with none. Timing loses RMB 34.5m before savings. Stretch assumes 25% of basket sales, all new, a 30% margin and 50% expense savings.')
para('At 8% and 15% discount rates, the mixed result is RMB 183 million and RMB 149 million. Doubling the upfront bill reduces it to RMB 101 million. Even the stretch case covers only 26% of the base mixed-payment hurdle calculated next.')
head('IV     /     THE OFFER','Who gains when half the price is stock?')
para('Each Giantec share receives RMB 48.60 plus 0.219592 newly issued GigaDevice shares. With 703.971 million existing shares, the buyer issues 35.059 million and pays RMB 7,759 million in cash. Sellers own 4.74% of the enlarged company. We assume equal economic rights, a fixed ratio and no additional financing friction.')
label('Table 16     Combined equity and allocation under base valuations')
tab([3.32,1.05,1.05,1.05],"""RMB million, except per share|Costs only|Mixed|Stretch
GigaDevice standalone equity|105,871|105,871|105,871
Giantec standalone equity|7,244|7,244|7,244
Net synergy over the alternative|−71|173|1,492
Combined value before cash payment|113,044|113,288|114,607
Cash paid to target holders|7,759|7,759|7,759
Equity left in the combined firm|105,285|105,529|106,847
Combined value per share|142.46|142.79|144.58
Seller proceeds per Giantec share|79.88|79.96|80.35
Original buyer shareholders’ NPV|−5,581|−5,349|−4,092
Buyer break-even quote per target share|53.50|55.32|65.16""",hi=(6,9,10))
note('Values are the sum of the two discounted businesses plus incremental cash flows. The buyer’s standalone value includes its best alternative and stays fixed across cases. Appendix B shows the separate adjustment if the partnership has value missing from that baseline.')
sub('Reconciling the three different hurdles')
para('Paying full economic value for the entire RMB 15,518 million price requires RMB 8,274 million above the target DCF. Of that gap, RMB 5,688 million separates the DCF from the close, and RMB 2,586 million is the headline premium.')
para('At the buyer’s RMB 150.39 standalone estimate, the issued shares cost original holders RMB 5,272 million at break-even. Adding cash and deducting the target’s RMB 7,244 million leaves **RMB 5,788 million** of required net synergy. With costs only, original holders lose RMB 5,581 million and sellers gain RMB 5,510 million over the target DCF. The difference is the RMB 71 million outlay. Sellers still receive less than the RMB 81 reference price.')
head('IV     /     THE OFFER','A case for the deal, and its limits')
para('The strongest objection to declining the bid is that our DCF could miss a durable change in Giantec’s growth. Holding the buyer value at RMB 150.39, the proposed terms transfer RMB 81.62 per target share at buyer break-even. With costs only, Giantec needs to be worth RMB 82.07. The mixed case reduces that threshold to RMB 80.54 and the stretch case to RMB 72.28.')
label('Table 17     The same RMB 97.20 quote under competing valuations')
tab([1.98,.86,.86,1.05,.94,.93],"""Case|Buyer value|Target value|Net synergy|Buyer NPV|Seller gets
Base, costs only|150.39|45.37|−71|−5,581|79.88
Base, stretch|150.39|45.37|1,492|−4,092|80.35
Target high, mixed|150.39|79.67|173|−133|81.58
Target high, stretch|150.39|79.67|1,492|+1,123|81.98
Both high, stretch|217.03|79.67|1,492|−1,102|95.91
At closes, stretch|221.32|81.00|1,492|−1,043|96.87""",hi=(4,),size=10.5)
note('Buyer value, target value and seller receipts are per share. Net synergy and original buyer shareholder NPV are in RMB millions. The issue price stays fixed at RMB 221.32. None of the scenarios represents an estimated probability.')
sub('Why the favorable case is fragile')
para('At RMB 79.67 per Giantec share, a half-cash offer needs RMB 312 million of net synergy. This valuation assumes 2031 sales of RMB 4.00 billion, up from RMB 2.58 billion in our base forecast. If both firms benefit from the same upturn, the shares issued cost more and the buyer loses RMB 1.10 billion even with stretch orders. Verify the two forecasts together and exclude existing growth from incremental orders.')
sub('What the sales team would have to document')
para('Using the base DCFs and 25% expense savings, the required order advantage is RMB 5.835 billion in present value, or RMB 1.546 billion annually for five years. With a 30% net cash margin, acquisition-only sales would need to equal **96.23%** of the global basket in Table 14. A single client power chip addresses a fraction of it. The upside case must therefore rest on independent target economics and verifiable new orders.')
head('V     /     FINANCING AND EXECUTION','The cash limit and the seller’s minimum')
para('November bond balances grew 8.3% year on year versus 4.5% for real-economy RMB loans. Seek quotes from banks and bond investors. Funding is uncommitted. Issue price RMB 221.32. [7, 14]',size=11.5,line=14.5,post=3)
label('Table 18     Funds available after buybacks and RMB 71.27m of costs')
tab([1.4,1.12,1.34,1.24,1.37],"""Reserve|Set aside|Cash for price|Cash limit|50% surplus
None|0|14,479|93.3023%|+6,720
Three months|4,160|10,319|66.4948%|+2,560
Six months|8,320|6,159|39.6873%|−1,600""",hi=(3,))
note('September cash equivalents of RMB 14,962m less RMB 412m of repurchases. Reserves use nine-month gross operating payments of RMB 12,480m. We exclude other Q4 flows and restricted investments. With no costs or gains, six months leave RMB 6,230m, or 40.1466% of the price. [1, 15]')
label('Figure 2     Base valuations, net synergy required by cash share (RMB bn)')
chart('gate')
note('Gray shows buyer break-even. The dark line includes the RMB 81 seller floor. It bottoms at RMB 5.69bn near 48% cash and reaches RMB 12.57bn at the internal limit (about 39.6873%).')
para('**High target with stretch orders.** Sellers get RMB 79.01 at the limit. Reaching RMB 81 takes about 46.6277% cash and at least RMB 1.077bn in new funds. With six months reserved, internal cash alone works in 0 of 4,040 tests (5 valuations × 8 scenarios × 101 mixes).',size=11.5,line=14.5,post=3)
para('**At 47% cash**, draw RMB 1.135bn of an assumed RMB 1.20bn line. RMB 65m remains. At 4%, annual pretax interest is RMB 45.4m. Before financing frictions, the buyer gains RMB 1.26bn and sellers get RMB 81.107. Check fees, cash flows, maturities and covenants.',size=11.5,line=14.5,post=3)
para('**Order test.** The buyer needs RMB 163m of net synergy and sellers need RMB 1,150m. At a 30% margin with stretch savings, verify customer approvals and units for 19.36% of Table 14 sales. At 75% of stretch orders, sellers get only RMB 80.988 (Appendix B).',size=11.5,line=15,post=3)

head('V     /     FINANCING AND EXECUTION','A negotiated route to full ownership')
para('If the evidence changes, seek a friendly absorption merger with GigaDevice surviving and Giantec’s listing ending. Each eligible target share would receive the same mix, subject to counsel confirming the cash component, dissent rights, tax treatment and listing mechanics. A block purchase alone would leave public minorities. A contested proxy campaign risks losing the engineers and partners that motivate the deal.')
sub('Whose cooperation matters')
para('At September 30, Shanghai Tianhao Technology held 33.415 million shares (21.02%), followed by Ningbo Yiding (2.72%) and Hong Kong Securities Clearing Company (2.34%, a nominee). If unchanged after November vesting, Tianhao’s block represents 20.93%. It is large enough to shape a vote. Its support is unknown. [2, 3]')
para('Giantec’s July application lists Chen Zuotao as chair and a member of its largest shareholder group, Zhang Jianchen as general manager, and Weng Huaqiang as board secretary. They sit alongside independent directors Luo Zhi, Chen Dong, Mao Zhenhua and Sun Kai. The November meeting confirmed seven directors. Ask independent directors to assess value, retention incentives and potential conflicts separately. [2, 3]')
sub('Approval sequence to verify before any approach')
para('**Mainland process.** The offer equals 72.53% of GigaDevice’s 2025 assets. The control-purchase screen exceeds the 50% restructuring threshold. Plan for valuation and audit work, board review, disclosure, shareholder approvals, creditor notices, Shanghai Stock Exchange review and CSRC registration. Model a two-thirds vote of rights represented at each meeting, subject to exclusions. Refresh the accounts and legal analysis at signing. [1, 16, 17]')
para('**Issue price.** Applying 80% to the buyer’s 20-, 60- and 120-session VWAPs gives RMB 179.98, 218.76 and 325.46. RMB 221.32 clears the first two screens. The actual reference period precedes a board announcement and requires justification. Assess lockups for applicable controlling holders. [8, 16]')
para('**Competition and Hong Kong.** Test turnover and overlap in SPD, and whether bundling could foreclose rival PMICs. Recheck the buyer’s Hong Kong transaction ratios, share mandates and connected interests, and the target’s listing application. Obtain any necessary clearances before closing. [3, 18, 19]')
head('V     /     FINANCING AND EXECUTION','What management should do next')
para('Authorize a limited study on a single client module. Require a named customer, identical hardware and the same validation standard for both routes. A six-week review can reveal the bottleneck even if full certification takes longer. Management should obtain a costed scope before committing funds.')
label('Table 19     Decision schedule and stopping conditions')
tab([1.2,2.75,2.52],"""Owner|Evidence to collect|Action if the test fails
Weeks 1–2 Legal and sales|Map the part, sales rights, IP use, exclusivity, consents and profit splits. Seek partner sign-off.|Remove restricted orders. Model the loss of existing business if control triggers termination.
Weeks 3–4 Engineering|Ask the module maker and brand for solo, joint and post-merger test dates. Include approval and closing time.|If all routes meet the same design freeze, award no timing benefit.
Weeks 5–6 Finance|Verify new orders, seller terms, fees, debt service and a binding term sheet for the tested mix.|Update both DCFs. Stop if buyer NPV is nonpositive, sellers refuse or the reserve is breached.""",left=(0,1,2))
sub('If a bidder emerges')
para('Seek a time-limited bilateral review once the tests pass. A competing chip supplier could value exclusivity more highly. A defensive response could include seeking a rival bidder or renewing exclusive contracts. Require a fresh valuation before matching any bid. Walk away if the seller demands protection against stock declines that would breach the recalculated ceiling. Do not use a proxy fight to overcome a rejection by the board or loss of partner consent.')
sub('If the transaction later closes')
para('On day one, retain the engineering leads and keep both support teams and customer warranties in place. By day 30, establish a rights register and assign one manager to each design. By day 100, compare approval dates, signed orders, engineer departures, lost SPD gross profit and collected cash with the partnership baseline. Defer product retirements until the customer has qualified a replacement. [20]')
para('**Board resolution.** Decline the RMB 97.20 bid. Pilot joint testing only with consent and a budget. Reopen talks if independent value, new orders and committed financing support the same terms. If cooperation meets the same deadline, assign no timing gain.')
head('APPENDIX A     /     VALUATION DETAIL','Reproducing the two equity values')
para('For the first year after the forecast, FCFF equals 2031 NOPAT × (1 + g) × (1 − g / ROIC). Divide by WACC − g and discount for five years. The terminal component supplies 59.8% of buyer and 70.8% of target year-end operating value. In the buyer model, the move to steady-state reinvestment lifts FCFF from RMB 3,949m to RMB 4,742m. Slower normalization would lower value.')
label('Table A1     Bridge from December 31 operations to December 15 equity')
tab([3.74,1.37,1.36],"""Base values, RMB million|GigaDevice|Giantec
PV of 2027–2031 FCFF at year-end 2026|21,720.2|1,494.3
PV of terminal value at year-end 2026|32,352.9|3,625.7
Year-end operating EV|54,073.1|5,119.9
Q4 FCFF, full quarter estimate|2,715.9|59.2
Operating EV at December 15¹|54,293.4|5,105.3
Net assets outside operations before Q4 accrual|49,333.9|2,089.8
Estimated Q4 cash accrued by December 15|2,243.6|48.9
Equity value|105,870.9|7,244.1
Issued shares, millions|703.971|159.654
Value per share|150.39|45.37""",hi=(5,8,10),pad=2.1)
note('¹ Add 16/92 of Q4 FCFF to year-end operating EV and discount 16/365 years. The other 76/92 enters the balance sheet. We assume cash accrues evenly and the remaining amount is received on December 31. The full-quarter row is informational.')
para('GigaDevice adds RMB 10,196m excess cash, RMB 34,802m for 1,085.67m CXMT shares at RMB 40.07 less 20%, and RMB 4,714m other investments, less RMB 378m debt and minority interests. Giantec adds RMB 799m cash and subscriptions, RMB 847m residual trading assets, RMB 426m for 3.049m SJ shares at RMB 153.70 less 9%, and RMB 205m other holdings, less RMB 37m liabilities and tax and RMB 150m operating cash. [1, 2, 6, 10, 11, 15]')
label('Table A2     Per-share sensitivity at each WACC, growth fixed at 2.5%')
tab([1.42]+[1]*5,"""Operating WACC|9%|10%|11%|12%|13%
GigaDevice|173.24|160.97|151.56|144.12|138.08
Giantec|60.01|53.43|48.42|44.46|41.27""")
note('The buyer’s reference price requires a 6.77% WACC including projected fourth-quarter cash. These one-variable sensitivities leave all operating assumptions unchanged.')
head('APPENDIX B     /     TRANSACTION DETAIL','From customer receipts to shareholder returns')
label('Table B1     Half new and half accelerated, cash at each year-end')
tab([.75,1.09,1.1,1.1,1.13,1.3],"""Year|Purchase|Partnership|Savings|Net change|PV at 10%
2027|92.35|0.00|3.53|95.88|86.80
2028|97.47|46.17|7.07|58.37|48.04
2029|106.49|48.74|7.07|64.82|48.50
2030|123.80|53.24|7.07|77.63|52.80
2031|123.80|61.90|7.07|68.97|42.65
2032|0.00|61.90|0.00|−61.90|−34.80""")
note('Purchase cash equals 10% of Table 14 sales times a 20% net contribution. Partnership cash equals half of the prior year’s purchase cash. The present value of changes is RMB 243.98m before outlays and RMB 172.71m after. No perpetual benefit is assumed.')
sub('How the exchange is valued')
para('Let A and T be buyer and target shares, a and b their standalone values per share, Q the quoted price, c the fraction paid in cash, I the fixed issue price and S net synergy. With cash C = cQT and new shares x = (1 − c)QT / I, the post-deal share value is P.')
eq('P = (Aa + Tb + S − C) / (A + x)')
eq('Buyer NPV = A(P − a)                 Seller value per share = (C + xP) / T')
eq('Buyer minimum S = C + xa − Tb           Maximum Q = (b + S / T) / [c + (1 − c)a / I]')
eq('Seller minimum S = (FT − C)(A + x) / x − Aa − Tb + C      for x > 0')
para('Use the larger threshold and check funding separately. With no new shares, compare cash alone with FT. At the seller floor F, P = a + [S − (F − b)T] / A. Solving c = (F/Q − P/I) / (1 − P/I) gives 46.6277% for high target and stretch orders. The assumed facility allows up to 47.4201%.',size=11.5,line=14.5,post=3)
para('At 47% cash, the required basket share is (1,149.90 + 71.27 − 46.96) / (0.30 × 20,212.82). At 75% of projected orders, 18.75% of the basket yields RMB 1,112.66m net synergy. The buyer gains RMB 902m but sellers receive RMB 80.988 per share. With the same line, only about 47.0403% to 47.4201% cash works.',size=11.5,line=15,post=5)
sub('Counting the partnership once')
para('Table 16 treats the buyer estimate as including its best alternative. If the mixed-case partnership is missing from the DCF, add its RMB 183.75m value to the buyer’s outside option. Retain the same incremental S because it already deducts the partnership. Buyer NPV becomes −RMB 5,357m and the ceiling falls to RMB 55.28. If another executable route is better, repeat the comparison with that route.')

head('APPENDIX C     /     CROSS-CHECKS','Combined operations and regulatory screens')
label('Table C1     Operating cash flow before and after the mixed case')
tab([2.05]+[.884]*5,"""RMB million|2027|2028|2029|2030|2031
Separate sales, summed|28,654|28,607|30,527|32,295|33,875
Combined FCFF, no change|9,159|6,618|5,239|4,820|4,524
Increment from Table B1|96|58|65|78|69
Combined FCFF, mixed|9,255|6,677|5,304|4,897|4,593""",hi=(4,))
note('These are cash flows before the upfront cost. The incremental comparison continues with −RMB 61.90m in 2032. No incremental terminal value or internal resale revenue is included. Sum the present values at the risks of the underlying businesses and use 10% for the incremental cash stream.')
sub('Does the choice of beta drive the answer?')
para('Regressing adjusted returns on the CSI 300 price index gives weekly unlevered betas of 1.932 for Ingenic and 1.875 for Puya over 256 and 253 observations ending December 11. We remove debt using D/E and a 15% tax assumption. Giantec’s 494 daily returns through December 15 give an equity beta of 2.676. We remove cash and investment exposures before shrinking the operating beta. Price-index and adjusted-share returns differ in dividend treatment. [6–11]')
para('Giantec’s five-year weekly operating beta gives 10.73% WACC and RMB 49.65 per share. Using the raw weekly equity beta of 1.650 gives 9.86% and puts the upside case at RMB 100.33. That approach assigns the risk of the whole portfolio to operations. We would require a separate case for the lower operating risk before relying on it.')
sub('Why a formal turnover calculation still matters')
para('China’s notification tests use prior-year combined worldwide turnover above RMB 12bn or domestic turnover above RMB 4bn. Each also requires at least two parties above RMB 800m domestically. The simple 2025 totals are RMB 10.42bn worldwide and RMB 3.36bn domestically, with Giantec at RMB 568m domestically. Rebuild turnover for the relevant groups, geographic attribution and filing year. A below-threshold review remains possible. [1, 2, 18]')
para('The 2025 revenue ratio is 13.27%. Excluding known treasury stock leaves 699.882227m buyer shares. At 50% cash the buyer issues 35.059m shares (5.01% of that base). At 47% it issues 37.162m (5.31%). For Hong Kong, recalculate all applicable ratios and aggregate related deals before drawing any classification conclusion. [1, 2, 15, 19]')
head('REFERENCES     /     1 OF 2','Company filings and market evidence')
note('Reference numbers in the text link claims to the sources listed here. Select any underlined title to open the source. Page numbers refer to PDF pages. English descriptions summarize Chinese documents.')
def cn(date,code,page=1):return f'https://static.cninfo.com.cn/finalpage/{date}/{code}.PDF#page={page}'
def stock(k,venue='sha'):return f'https://stockanalysis.com/quote/{venue}/{k}/history/'
def tc(k,per='week',start='2021-12-01',n=420):return f'https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param={k},{per},{start},2026-12-15,{n},qfq'
def em(k):return f'https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=1.{k}&fields1=f1,f2,f3,f4,f5,f6&fields2=f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61&klt=101&fqt=0&beg=20260601&end=20261215&lmt=180'
def hkg(p):return f'https://www1.hkexnews.hk/app/sehk/2026/108769/documents/sehk26072800991_c.pdf#page={p}'
def mon(p):return f'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0130/2026013000008_c.pdf#page={p}'
def gd(p):return 'https://www.gigadevice.com/product/analog/assp/assp-for-ddr/'+p
source(1,'GigaDevice Semiconductor Inc.',[('2025 annual report, pp. 7, 13, 37, 53, 176–178',cn('2026-03-31','1225061352',176)),('2026 interim report, pp. 9–12, 134–135, 143',cn('2026-08-19','1225480384',134)),('Q3 2026, pp. 1–12',cn('2026-10-30','1225641959')),('Share capital, September 28, 2026',cn('2026-09-28','1225586164'))])
source(2,'Giantec Semiconductor Corporation.',[('2025 annual report, pp. 9, 14, 20–21, 41–42, 215–216',cn('2026-03-21','1225021661',41)),('2026 interim report, pp. 12, 119, 159, 183',cn('2026-08-15','1225475815',12)),('Q3 2026, pp. 1–14',cn('2026-10-24','1225620951')),('November vesting, p. 12',cn('2026-11-10','1225664286',12)),('November meeting, pp. 1–2',cn('2026-11-14','1225670804'))])
source(3,'Giantec. Hong Kong application proof, July 28, 2026. Draft.',[('Market, pp. 97–101, 119',hkg(101)),('Co-development, p. 140',hkg(140)),('Product mix, pp. 151–152',hkg(151)),('Customers and exclusivity, pp. 159–163',hkg(163)),('Shareholders and directors, pp. 192–201',hkg(196))])
source(4,'Montage Technology.',[('January 30, 2026 prospectus, pp. 136–139, market chart',mon(139)),('Supplier discussion, pp. 218–220',mon(218)),('2026 interim report, pp. 18, 33–34',cn('2026-08-29','1225530486',18)),('Client portfolio, September 29, 2026','https://www.montage-tech.com/cn/Press_Releases/20260929')])
source(5,'Product and platform evidence.',[('GigaDevice PMIC catalog',gd('pmic-for-ddr')),('SPD catalog',gd('spd-temp-sensor')),('Renesas DDR5 solutions','https://www.renesas.com/en/products/memory-logic/memory-interface-products/ddr5-solutions'),('Rambus client chipsets, May 20, 2025','https://investor.rambus.com/press-releases/press-release-details/2025/Rambus-Delivers-Industry-Leading-Client-Chipsets-for-Next-Generation-AI-PC-Memory-Modules/default.aspx'),('Micron LPCAMM2 launch, May 7, 2024','https://investors.micron.com/news/press-release/2024/Micron-Delivers-Crucial-LPCAMM2-with-LPDDR5X-Memory-for-the-New-AI-Ready-Lenovo-ThinkPad-P1-Gen-7-Workstation-05-07-2024/default.aspx')])
source(6,'Stock Analysis. December 15, 2026 market cross-checks.',[('Giantec',stock(688123)),('GigaDevice A',stock(603986)),('GigaDevice H',stock(3986,'hkg')),('CXMT',stock(688825)),('SJ Semiconductor',stock(688820))])
source(7,'Capital markets and exchange rates.',[('Securities Times, December 16, reporting the prior close','https://www.stcn.com/article/detail/4382831.html'),('Damodaran, country risk, July 2026, p. 18','https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/countryrisk2026.pdf#page=18'),('Xinhua, December 15 central parity rates','https://www.xinhuanet.com/fortune/20261215/74bf57309a644e52a2ee11ebc2a94d6e/c.html')])
source(8,'Eastmoney daily turnover and Tencent adjusted prices.',[('Giantec daily',em(688123)),('GigaDevice daily',em(603986)),('CSI 300 weekly',tc('sh000300')),('Ingenic',tc('sz300223')),('Puya',tc('sh688766')),('Giantec daily returns',tc('sh688123','day','2024-12-01',640))])
source(9,'Peer filings.',[('Ingenic 2025, p. 105',cn('2026-03-28','1225045085',105)),('Ingenic Q3 2026, pp. 3, 9–14',cn('2026-10-28','1225631045',9)),('Puya 2025, p. 143',cn('2026-03-21','1225023836',143)),('Puya Q3 2026, pp. 2, 8–14',cn('2026-10-30','1225644653',8))])
source(10,'SJ Semiconductor Corporation.',[('Listing announcement, April 20, 2026, pp. 13, 46–48',cn('2026-04-20','1225123800',48))])
source(11,'Buyer cycle and investment data.',[('CXMT Q3 2026, p. 4',cn('2026-10-31','1225649723',4)),('GigaDevice 2021, p. 15','https://stockn.xueqiu.com/SH603986/20220427540132.pdf#page=15'),('2022, p. 15',cn('2023-04-28','1216668870',15)),('2023, p. 16',cn('2024-04-20','1219696457',16)),('2024, p. 186',cn('2025-04-26','1223305062',186))])
note('Live catalogs and historical price sites may change. Price histories are truncated at December 15, 2026. The H share is translated at RMB 0.85608 per HKD. Daily closes and traded values are retained in the supporting price file. The market premium uses the A-share close.')
head('REFERENCES     /     2 OF 2','Transactions, liquidity and rules')
source(12,'GigaDevice Semiconductor (Beijing) Inc. May 9, 2019.',[('Share and cash purchase of Silead and related financing, summary, pp. 5, 7–8, 11',cn('2019-05-09','1206243916',7))])
source(13,'Ingenic Semiconductor Co., Ltd. May 19, 2020.',[('Implementation and new-share listing report on Beijing Xicheng and Shanghai Chengyu, pp. 9–11, 15–16',cn('2020-05-19','1207823867',11))])
source(14,'People’s Bank of China.',[('November 2026 financial statistics, reproduced December 15 by the Shanghai municipal financial authorities, sections 1–5','https://jrj.sh.gov.cn/SCGK194/20261215/2e32f261ee514fc2b90323d259a3d889.html')])
source(15,'GigaDevice. Cumulative share repurchases.',[('Through September, p. 2',cn('2026-10-09','1225597072',2)),('Through November, p. 2',cn('2026-12-03','1225702861',2))])
source(16,'China Securities Regulatory Commission.',[('Order No. 230, May 16, 2025, attachment 1, major asset restructuring measures, arts. 12, 14, 21–28, 46 and 50','https://www.csrc.gov.cn/csrc/c101953/c7558586/content.shtml'),('Consolidated text','https://neris.csrc.gov.cn/falvfagui/rdqsHeader/mainbody?navbarId=1&secFutrsLawId=5a0831b399cd4476ae244224553298fd')])
source(17,'PRC corporate procedure and exchange review.',[('Company Law, 2023 revision, arts. 116 and 218–221','https://www.samr.gov.cn/xyjgs/flfg/art/2024/art_d4e84936a8a744f8928ac7aec7594345.html'),('Shanghai Stock Exchange, major restructuring review rules, May 2025, including art. 84','https://www.sse.com.cn/lawandrules/sselawsrules2025/stocks/review/recombination/c/c_20250519_10779360.shtml')])
source(18,'State Council of the PRC.',[('Order No. 773, January 22, 2024, notification thresholds for concentrations of undertakings, arts. 3–4','https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/fldzfes/art/2024/art_58bfdf32244e42708c71c01234c6afaf.html')])
source(19,'Hong Kong Exchanges and Clearing.',[('Main Board Listing Rules, Chapter 14, rules 14.06–14.08, notifiable transactions and percentage ratios','https://www.hkex.com.hk/-/media/HKEX-Market/Listing/Rules-and-Guidance/Other-Resources/Continuing-Obligations-and-Annual-Listing-Fees/Continuing-Obligation-Fee/chapter_14.pdf#page=15'),('Equity capital ratio and treasury shares','https://en-rules.hkex.com.hk/sites/default/files/net_file_store/Update_145_Attachment.pdf#page=27')])
source(20,'Oh, S. (2026). FIN 535, Peking University HSBC Business School.',[('Final Project Guide, pp. 4, 6–8. Lectures 1–4 on sourcing, payment, bidding and comparables, Lecture 6 on cash flow, Lecture 7 on discount rates and synergy, and Lecture 10 on implicit contracts. Course materials.',None)])
source(21,'Infineon Technologies and Cypress Semiconductor. June 3, 2019.',[('Joint announcement of the proposed cash acquisition, Exhibit 99.1, transaction terms','https://www.sec.gov/Archives/edgar/data/791915/000110465919033282/a19-10962_1ex99d1.htm')])
sub('Scope and limitations')
para('This is a hypothetical acquisition study prepared with AI assistance for group review. It uses public filings and analyst assumptions. No issuer, customer or lender has confirmed the proposed terms. The valuation and regulatory screens require updated diligence before any real transaction. Course use is subject to the instructor’s approval.',size=11,line=15)
end()

