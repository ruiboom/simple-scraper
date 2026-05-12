# Lloyds Bank Personal Savings — Knowledge Base

> A clean, deduplicated, structured reference for everything on the Lloyds Bank
> public website's personal-savings pages. Optimised for use as a knowledge
> base for a retrieval-augmented (RAG) chatbot.

---

## 1. About this document

### 1.1 Scope

This knowledge base covers Lloyds Bank's **personal savings products and
guidance** as published on the public Lloyds Bank UK website. It includes:

- Every named personal savings account currently offered (Easy Saver, Club
  Lloyds Saver, Online Fixed Bonds, etc.)
- The "Standard Saver" and "Instant Cash ISA" rollover accounts that other
  Lloyds savings products mature into
- All published explainers under "Savings support / Help and guidance"
  (concepts like AER, base rate, ISAs, tax, FSCS protection, planning, etc.)
- Account-management how-tos (closing an account, fixed-rate maturity,
  variable-rate renewal)
- Features (Save the Change) and calculators
- Existing-customer base-rate communications
- The current cashback switch promotion (date-stamped)

**Out of scope** (referenced but not detailed): current accounts, mortgages,
credit cards, loans, investing products (share dealing, Ready-Made
Investments), insurance, pensions, business banking, international banking,
and individual cash-ISA product pages (where their own dedicated pages were
not scraped — they appear only via cross-reference and comparison-table
entries).

### 1.2 Source and freshness

- **Source:** scraped from `www.lloydsbank.com` (personal savings section).
- **Scrape date:** early-to-mid May 2026.
- **Time-sensitive content** is flagged inline with an _as of_ stamp. The
  most date-sensitive items are:
  - The cashback promotion in §12.
  - Bank of England base-rate references (most recent change: 18 December
    2025, 4.00% → 3.75%).
  - The current tax-year ISA allowance (£20,000) and Junior ISA allowance
    (£9,000).
  - Some Club Lloyds eligibility wording specific to Lloyds Premier accounts
    opened on or after 20 May 2025.

### 1.3 How this document is organised

The 12 top-level sections are arranged from product detail outwards:
products first (the most-asked questions for a savings chatbot), then
comparison views, then the conceptual and regulatory layer, then planning,
then account-management how-tos, then tools, then live announcements and
promotions.

Each product entry uses an identical schema so the RAG can extract
consistent fields (rate, eligibility, deposit, withdrawal, term, etc.).
Conceptual explainers each end with a short "key facts" bullet list to
support sentence-level retrieval.

Cross-references use intra-document section numbers (e.g. _see §5.1_).
Source paths (e.g. `pages/savings__easy-saver.md`) point back to the
original scraped files for traceability.

### 1.4 Glossary at a glance

A more detailed glossary is in §5. The headline definitions are:

- **AER (Annual Equivalent Rate)** — what you'd earn if interest were paid
  and compounded once per year. Used to compare savings accounts (see §5.1).
- **Gross rate** — interest before tax, before compounding (see §5.2).
- **Tax-free rate** — interest that is exempt from UK income tax (typically
  ISAs).
- **Variable rate** — can change after opening, often after a Bank of
  England base-rate change.
- **Fixed rate** — locked in for the account's term and does not change.
- **FSCS** — the Financial Services Compensation Scheme, which protects up
  to **£120,000** of eligible deposits per person, per banking group (see
  §7.1).
- **PSA (Personal Savings Allowance)** — interest you can earn on non-ISA
  savings before paying tax (see §6.4).
- **ISA (Individual Savings Account)** — a tax-efficient savings or
  investment account; current annual allowance £20,000 (see §6.1).

---

## 2. Savings at Lloyds — overview

### 2.1 What Lloyds offers

Lloyds Bank offers personal savings across five broad categories:

1. **Instant-access (easy-access) variable-rate accounts** — withdraw
   whenever, lower rates. Examples: Easy Saver, Club Lloyds Saver, Club
   Lloyds Advantage Saver, Standard Saver.
2. **Fixed-rate fixed-term accounts** — lock money away for a defined term,
   higher rates. Examples: Online Fixed Bonds (1-year, 2-year), Lend a Hand
   Fixed Savings Account (3 years), and (referenced for completeness) the
   1-Year and 2-Year Fixed Rate Cash ISAs.
3. **Regular monthly savers** — fixed rate, fixed term, requires regular
   monthly contributions within a min/max band. Examples: Monthly Saver,
   Club Lloyds Monthly Saver.
4. **Children's accounts** — variable-rate, opened by an adult on behalf of
   a child. Examples: Child Saver, Smart Start, Junior Cash ISA.
5. **Cash ISAs** — tax-efficient versions of variable and fixed-rate
   savings. Lloyds offers Cash ISA Saver, Instant Cash ISA, 1-Year and
   2-Year Fixed Rate Cash ISAs, Club Lloyds Advantage ISA Saver, and Junior
   Cash ISA. (Detailed product pages for these ISAs were not in the scrape;
   they appear here via the comparison tables in §4 and the ISA explainers
   in §6.)

Several of the highest-rate accounts (Club Lloyds Saver, Club Lloyds
Advantage Saver, Club Lloyds Monthly Saver, Club Lloyds Advantage ISA
Saver) are **gated behind a Club Lloyds or Lloyds Premier current account**.

### 2.2 Who can open a Lloyds savings account

The baseline eligibility for a personal Lloyds savings account is:

- Age 16 or over (some products require 18, and children's accounts have
  their own age rules).
- **UK resident.** Lloyds does **not** open new savings accounts for non-UK
  residents (see §7.2 for the detailed policy).
- For Club Lloyds products: hold an eligible Club Lloyds or Lloyds Premier
  current account.
- For Online Fixed Bonds: at least £500 to deposit.
- For Lend a Hand: not a named applicant on the linked Lend a Hand
  mortgage; resident in England or Wales.

### 2.3 How to open an account

Most Lloyds savings accounts can be opened via four routes:

- **Online** — usually requires sole-name application only; joint
  conversion is done after opening (see §4.6).
- **Lloyds mobile app** — must already be registered for online banking.
- **In a branch** — bring proof of ID.
- **By phone** — required for Club Lloyds Mayfair or Private Banking
  customers applying for certain products.

Standard Saver and Instant Cash ISA cannot be applied for directly — they
are the default "rollover" destinations for accounts that have reached
maturity.

---

## 3. Savings accounts — full catalogue

> Every product Lloyds currently offers, in a uniform schema. Rates and
> figures are as published on the source pages at the time of the scrape.
> The Financial Services Compensation Scheme (FSCS) protects up to
> **£120,000** of eligible deposits — this applies to every product below
> and is covered in detail in §7.1.

### 3.1 Easy Saver

**One-line summary.** Instant-access variable-rate savings account for UK
residents aged 16+. Designed for flexible everyday saving with unlimited
withdrawals.

**Account type.** Instant access / easy-access variable rate.

**Headline rate.** Up to **1.00% AER / gross variable**, tiered:

| Balance | Rate |
| --- | --- |
| £1 – £24,999 | 0.75% AER / gross |
| £25,000 – £99,999 | 0.90% AER / gross |
| £100,000+ | 1.00% AER / gross |

The rate applies to the **full balance** (i.e. the band you land in
applies to every pound, not just the amount above the threshold).

**Eligibility.**

- Aged 16 or over
- UK resident
- Holders of a maturing Smart Start savings account roll into Easy Saver

**Balance limits.**

- Minimum to open: £1
- Maximum balance: not stated

**Deposits.** Lump sum or ongoing top-ups, no monthly cap. Save the Change
available if linked to a Lloyds current account (see §10.1).

**Withdrawals.** Unlimited, no charges. Transfer to another Lloyds account,
to a third-party financial provider, or withdraw at a branch counter.

**Interest.** Paid **annually** (12 months after opening). Variable rate —
may change if the Bank of England base rate changes.

**Term.** No fixed term, but after 12 months the account changes to a
Standard Saver. Lloyds contacts customers in advance to explain options.

**How to apply.** Online (sole name only — joint conversion in branch or
by phone after opening), via the Lloyds mobile app (must be registered for
online banking), in branch, or by phone.

**Key terms & notes.**

- Customers can hold up to **five Easy Saver accounts** and name each one
  separately (e.g. for different goals).
- Worked examples (rate held flat for 12 months, no further deposits or
  withdrawals): £1,000 → £1,007.50; £25,000 → £25,225.00; £100,000 →
  £101,000.00.
- T&Cs PDF: `easy-saver-conditions.pdf`.

**Source.** `pages/savings__easy-saver.md`.

### 3.2 Standard Saver

**One-line summary.** Default rollover instant-access account that other
Lloyds savings accounts change into at the end of their term. **Cannot be
applied for directly** by new customers.

**Account type.** Instant access / easy-access variable rate (rollover
destination).

**Headline rate.** Up to **1.00% AER / gross variable**, tiered:

| Balance | Rate |
| --- | --- |
| £1 – £24,999 | 0.75% AER / gross |
| £25,000 – £99,999 | 0.90% AER / gross |
| £100,000+ | 1.00% AER / gross |

Same tier band as Easy Saver. Rate applies to the full balance.

**Eligibility.** **Only** for customers whose prior Lloyds savings account
has reached the end of its term. Source products that roll into Standard
Saver:

- Club Lloyds Saver
- Club Lloyds Monthly Saver
- Club Lloyds Advantage Saver
- Easy Saver
- Monthly Saver
- Fixed Bond / Online Fixed Bond
- Lend a Hand Fixed Savings Account
- Smart Start (savings portion)

Lloyds states explicitly: _"This account is not for any other customers."_

**Balance limits.** Inherits balance from the previous account. Tier bands
as above.

**Deposits.** Account is created by rollover; sort code and account number
**stay the same** as the previous account. Further deposits are permitted.

**Withdrawals.** Unlimited, no charges. Account can be closed at any time.

**Interest.** Paid annually. Variable rate.

**Term.** None — ongoing instant-access.

**How to apply.** Cannot be applied for directly. Manage online, in the
app, in branch, or by phone. Lloyds contacts customers before the prior
account's term ends to explain renewal options.

**Key terms & notes.**

- The sort code and account number carry over from the previous account.
- Lloyds encourages customers to "review your options" before passively
  rolling over — see §9.2 and §9.3 for maturity and renewal flows.
- Worked examples mirror Easy Saver: £1,000 → £1,007.50; £25,000 →
  £25,225.00; £100,000 → £101,000.00.
- T&Cs PDF: `standard_saver_conditions.pdf`.

**Source.** `pages/savings__standard-saver.md`.

### 3.3 Club Lloyds Saver

**One-line summary.** Exclusive variable-rate instant-access savings
account for Club Lloyds and Lloyds Premier current account customers.

**Account type.** Instant-access variable rate (Club Lloyds exclusive).

**Headline rate.** Up to **1.20% AER / gross variable** (monthly or annual
interest), tiered:

| Balance | Monthly interest | Annual interest |
| --- | --- | --- |
| £1 – £24,999 | 0.95% gross / 0.95% AER | 0.95% gross / 0.95% AER |
| £25,000 – £99,999 | 1.09% gross / 1.10% AER | 1.10% gross / 1.10% AER |
| £100,000+ | 1.19% gross / 1.20% AER | 1.20% gross / 1.20% AER |

Rate applies to the full balance.

**Eligibility.**

- Aged 18 or over
- UK resident
- Holds a Club Lloyds or Lloyds Premier current account. Qualifying
  current accounts: Club Lloyds, Club Lloyds Silver, Club Lloyds Gold,
  Club Lloyds Platinum, Club Lloyds Premier, Club Lloyds Mayfair current
  account, Club Lloyds Mayfair High Interest cheque account, Club Lloyds
  Private Banking Premier current account, Club Lloyds Private Banking
  account.

**Balance limits.**

- Minimum to open: £1
- Maximum balance: £9,000,000

**Deposits.** Open with between £1 and £9 million. No monthly cap stated.

**Withdrawals.** Unlimited, no charges. Withdraw to another Lloyds
account, to a third-party financial provider, or via branch counter. Money
available straight away.

**Interest.** Choice of **monthly or annually** at application (two
separate apply routes). Variable.

**Term.** After 12 months the account changes to a Standard Saver. Lloyds
contacts customers in advance.

**How to apply.** Online (sole name), via the Lloyds app, in branch, or by
phone. Two separate apply links exist: "Open with annual interest" and
"Open with monthly interest". **Mayfair or Private Banking customers
cannot open online** — call **0345 300 2750** (8am–6pm, 7 days a week;
not all Telephone Banking services are 24/7).

**Key terms & notes.**

- Up to **five Club Lloyds Saver accounts** can be held, each nameable.
- Online application is sole name; joint conversion in branch or by phone
  after opening (see §4.6).
- Worked examples (rate flat 12 months): £1,000 → £1,009.50; £25,000 →
  £25,275.00; £100,000 → £101,200.00.
- T&Cs PDF: `club-lloyds-saver-conditions.pdf`.

**Source.** `pages/savings__club-lloyds-saver.md`.

### 3.4 Club Lloyds Advantage Saver

**One-line summary.** Instant-access savings account for Club
Lloyds / Lloyds Premier customers that rewards low withdrawal activity
with a significantly higher rate.

**Account type.** Instant-access variable rate with withdrawal-conditional
bonus (Club Lloyds exclusive).

**Headline rate.**

- **2.75% AER / 2.72% gross variable**, monthly interest, if **3 or fewer
  withdrawals** are made in the 12 months after opening.
- **0.65% AER / gross** if 4 or more withdrawals are made. The lower rate
  applies from the month the **fourth withdrawal** is made, through to
  the end of the account year.

Rate applies on balances from £1.

**Eligibility.** Same as Club Lloyds Saver (§3.3): age 18+, UK resident,
holds an eligible Club Lloyds or Lloyds Premier current account.

**Balance limits.**

- Minimum to open: £1
- Maximum balance: not stated on the page

**Deposits.** Open with just £1. No monthly cap stated. Save the Change
available if linked to a Lloyds current account.

**Withdrawals.** Unlimited and free of charge, but the **withdrawal count
directly affects the rate** for the rest of the account year. Withdraw to
another Lloyds account, to a third-party provider, or via branch counter.

**30-day cooling-off period.** Cancel free of charge within 30 days of
opening.

**Interest.** Paid **monthly**, on the same date the account was opened.
Variable.

**Term.** After 12 months the account changes to a Standard Saver.

**How to apply.** Online, via the Lloyds app, in branch, or by phone.

**Key terms & notes.**

- Up to **five Club Lloyds Advantage Saver accounts** can be held, each
  nameable.
- Open in sole name; joint conversion after opening.
- Worked examples illustrate the withdrawal trap: £1,000 with no
  withdrawals → £1,027.54 after 12 months; £1,000 with £10 withdrawn on
  day 1 of each of the first four months → £971.33 after 12 months (i.e.
  breaching the 3-withdrawal threshold can leave you below the starting
  deposit).
- T&Cs PDF: `club-lloyds-advantage-saver-conditions.pdf`.

**Source.** `pages/savings__club-lloyds-advantage-saver.md`.

### 3.5 Club Lloyds Monthly Saver

**One-line summary.** 12-month fixed-rate regular monthly savings account
exclusive to Club Lloyds customers (and post-20-May-2025 Lloyds Premier
account holders).

**Account type.** Regular monthly fixed-rate savings (Club Lloyds
exclusive).

**Headline rate.** **6.25% AER / gross fixed** on balances of £1+ for 12
months. Interest paid 12 months after opening.

**Eligibility.**

- Aged 18 or over
- UK resident
- Hold a Club Lloyds current account, or a Lloyds Premier current account
  opened **on or after 20 May 2025**.
- Have not opened a Club Lloyds Monthly Saver in the last 12 months.
- Qualifying Club Lloyds current accounts as listed under §3.3.
- Mayfair / Private Banking customers must phone to apply.

**Balance limits.**

- Minimum monthly deposit: £25
- Maximum monthly deposit: £400 (combined cap across standing order plus
  any bank transfers)
- Maximum projected balance after 12 months at full contribution:
  **£4,950.00** (at £400/month)
- **Only one** Club Lloyds Monthly Saver per customer, sole or joint.

**Deposits.** £25–£400 every month via one standing order or a bank
transfer. Payment must reach the account before the **25th of the
month**. Monthly amount can vary within the £25–£400 band; ad-hoc
top-ups by bank transfer are allowed provided the total monthly deposit
stays within £400.

**Withdrawals.** Unlimited, no charges. Online transfers out only to
another Lloyds account. **Withdrawn money may not be replaceable** because
of the monthly deposit cap.

**Interest.** Paid **once, 12 months after opening**. Fixed (does not
change during the term). Calculated daily.

**Term.** 12 months fixed. At maturity:

- The account changes to a Standard Saver.
- A **new** Club Lloyds Monthly Saver can then be opened for another
  12-month term, with a new sort code and account number.
- A new standing order must be set up (£25–£400); cancel the old one
  unless you want to keep paying into the Standard Saver.

**How to apply.** Online, via the Lloyds app, in branch, or by phone.
Mayfair / Private Banking customers must call.

**Key terms & notes.**

- If the account is closed within the 12-month term, you cannot open
  another until the original anniversary date.
- Rate is fixed and will not change during the term.
- T&Cs PDF: `club-monthly-and-easy-saver-conditions.pdf`.

**Source.** `pages/savings__club-lloyds-monthly-saver.md`.

### 3.6 Monthly Saver

**One-line summary.** 12-month fixed-rate regular monthly savings account
for Lloyds current account holders aged 16+.

**Account type.** Regular monthly fixed-rate savings.

**Headline rate.** **5.25% AER / gross fixed** on balances of £1+ for 12
months. Interest paid 12 months after opening.

**Eligibility.**

- Aged 16 or over
- UK resident
- Hold a Lloyds Bank current account
- Have not opened a Monthly Saver in the last 12 months

**Balance limits.**

- Minimum monthly deposit: £25
- Maximum monthly deposit: £250 (combined cap across standing order plus
  bank transfers)
- Maximum projected balance after 12 months at full contribution:
  **£3,078.75** (at £250/month)
- **Only one** Monthly Saver per customer, sole or joint.

**Deposits.** £25–£250 every month via one standing order or bank
transfer. Payment must reach the account before the 25th of the month.
Ad-hoc top-ups by bank transfer allowed within the £250 monthly cap.

**Withdrawals.** Unlimited, no charges. Online transfers out only to
another Lloyds account. Withdrawn money may not be replaceable due to the
monthly cap.

**Interest.** Paid **once, 12 months after opening**. Fixed. Interest
accumulates daily.

**Term.** 12 months fixed. At maturity, interest is paid and the account
changes to a Standard Saver. A new Monthly Saver can then be opened for
another 12 months with a new standing order (£25–£250).

**How to apply.** Online, via the Lloyds app, in branch, or by phone.

**Key terms & notes.**

- If the account is closed before the end of the term, you cannot open
  another until the term ends.
- Rate is fixed.
- T&Cs PDF: `monthly-saver-conditions.pdf`.

**Source.** `pages/savings__monthly-saver.md`.

### 3.7 Child Saver

**One-line summary.** Trust-style children's variable-rate savings account
opened by an adult on behalf of a child aged 15 or under.

**Account type.** Children's variable-rate savings (held in trust by an
adult for a child).

**Headline rate.** Up to **2.25% AER / 2.23% gross variable** (monthly
interest), tiered:

| Balance | Rate |
| --- | --- |
| £1 – £5,000 | 2.25% AER / 2.23% gross |
| Over £5,000 | 0.75% AER / 0.75% gross |

Higher rate applies to the first £5,000; the lower rate applies to the
excess above £5,000.

**Eligibility.**

- The **adult applicant** must be 18+, a UK resident, and already have a
  Lloyds current account.
- The **child** must be aged 15 or under.
- If the adult is not the parent or legal guardian, they need the
  parent's / guardian's permission to open the account.
- A child can have at most **two Child Saver accounts**.

**Balance limits.**

- Minimum to open: £1
- Maximum balance: £9,000,000
- Tiered rates as above

**Deposits.** Save when you like; no monthly cap stated. Open with between
£1 and £9 million.

**Withdrawals.** Unlimited, no charges.

**Interest.** Paid monthly. Variable.

**Term.** On the child's 16th birthday the account changes to an adult
Easy Saver. Lloyds contacts the child when they turn 16 to tell them
Lloyds holds their personal information; the adult is contacted before
this.

**How to apply.** Online (with document upload via scanner, smartphone,
tablet, or computer with a camera) or in branch (bring proof of own and
child's ID). Also manageable in the app and by phone.

**Key terms & notes.**

- ID requirements: must be valid, not expired, all details clear, and the
  name must match the application. A **full birth certificate** must
  include both the child's and the parent's details — a **short birth
  certificate is not accepted**. A Welsh birth certificate's both sides
  must be uploaded as one document, or use a branch. **No screenshots
  accepted.**
- After opening, Lloyds sends a letter to the child's address informing
  the parent or legal guardian. If they object, the account is closed and
  the money returned.
- Worked examples: £1,000 → £1,022.52 after 12 months; £6,000 → £6,119.40
  after 12 months (illustrates the two-tier rate above £5,000).
- T&Cs PDF: `child-saver-conditions.pdf`.

**Source.** `pages/savings__child-saver.md`.

### 3.8 Online Fixed Bonds (1-Year and 2-Year)

**One-line summary.** Fixed-rate, fixed-term lump-sum savings bonds in
1-year or 2-year terms for UK residents aged 16+ willing to lock money
away.

**Account type.** Fixed-rate, fixed-term lump-sum savings bond (online).

**Headline rate.**

- **1-year term: 3.80% AER / gross fixed**, interest paid after 12 months.
  **Plus an extra 0.50% AER / gross** for Lloyds Premier personal current
  account holders whose Premier account has been open for **at least 8
  days**.
- **2-year term: 4.30% AER / gross fixed**, interest paid annually (each
  12-month anniversary).

**Eligibility.**

- Aged 16 or over
- UK resident
- At least **£500** to save
- Willing to lock money away for the full term

**Balance limits.**

- Minimum to open: **£500** — must be paid in within **10 days of
  opening** (multiple payments allowed within those 10 days).
- Maximum balance: **£10,000,000**
- After the 10-day funding window, no further deposits can be made.

**Deposits.** Single or multiple deposits, all within 10 days of opening.

**Withdrawals.**

- **No withdrawals allowed during the term.**
- Account can be closed early only by visiting a branch with a counter.
- Early-closure penalties: **1-year term — 90 days' gross interest;
  2-year term — 180 days' gross interest**. May get back less than was
  paid in.

**Interest.** Paid **annually** (1-year: at 12 months; 2-year: at each
12-month anniversary). Fixed — does not change during the term.

**Term.** 1 year or 2 years (chosen at application). At maturity the
account changes to a Standard Saver. Lloyds contacts the customer in
advance to explain options (see §9.2 for the maturity flow).

**How to apply.** Online, via the Lloyds app, in branch, or by phone.
Separate apply routes for 1-year and 2-year. Online applications must be
sole name; joint conversion in branch after opening.

**Key terms & notes.**

- Can hold up to **1 Online Fixed Bond 1-Year** and up to **5 Online
  Fixed Bond 2-Year** accounts, each nameable.
- Worked examples: £1,000 in 1-year → £1,038.00 after 12 months; £1,000
  in 2-year → £1,087.84 after 24 months.
- The Lloyds Premier +0.50% bonus on the 1-year term requires the Premier
  current account to be open for at least 8 days.
- T&Cs PDF: `online-fixed-bond-conditions.pdf`.

**Source.** `pages/savings__online-fixed-bonds.md`.

### 3.9 Lend a Hand Fixed Savings Account

**One-line summary.** 3-year fixed-rate savings account used as security
against a Lloyds Lend a Hand mortgage, allowing a family member to help a
first-time buyer onto the property ladder without gifting the deposit.

**Account type.** 3-year fixed-rate savings account linked to the Lend a
Hand mortgage; held in sole name; subject to a Legal Charge in Lloyds'
favour.

**Headline rate.** **5.00% AER / 5.00% gross fixed** on balances of £1+,
paid annually for the 3-year term.

**Eligibility.**

- Aged 18 or over
- Resident in **England or Wales**
- Not a named applicant on the Lend a Hand mortgage
- Either the saver or the mortgage applicant must have a Club Lloyds or
  Lloyds Premier current account
- A family member must have started a Lend a Hand mortgage application
  with Lloyds
- **Sole name only** — cannot be held jointly

**Balance limits.**

- Required deposit: **exactly 10%** of the property purchase price
- Maximum deposit: **£50,000**
- Lloyds takes a **Legal Charge** over the deposit balance (not the
  interest)

**Deposits.**

1. The saver first opens an Easy Saver or Club Lloyds Saver to pay the
   deposit into.
2. Lloyds receives the deposit at least **7 working days before property
   purchase completes** (excluding Saturdays, Sundays, and English bank
   holidays).
3. Before completion, the originating account is **converted** into the
   Lend a Hand Fixed Savings Account.
4. The 3-year term starts on the day the account becomes a Lend a Hand
   Fixed Savings Account.

No further deposits can be made once the account is Lend a Hand.

**Withdrawals.**

- **No withdrawals during the 3-year term.** Account cannot be closed
  early.
- If the mortgage falls into default or arrears, Lloyds can withdraw
  funds from the savings to cover them — the saver **may get back less
  than deposited.**

**Interest.** Paid **annually**, on the anniversary of the conversion to
Lend a Hand. Fixed. Paid into the account the saver nominated when
opening the original Easy Saver / Club Lloyds Saver (can be the Lend a
Hand account itself or another account in the saver's name).

**Term.** 3 years. At end of term:

- Account changes to a Standard Saver.
- If the mortgage has been kept up to date, the Legal Charge is released
  and savings are accessible.
- If the mortgage has not been kept up to date, the Legal Charge can
  continue on the Standard Saver until the mortgage is up to date.
- The Legal Charge can also be released earlier if the Lend a Hand
  mortgage is paid off in full during the term.

**How to apply.** Via the Lend a Hand mortgage process. The saver opens
an Easy Saver or Club Lloyds Saver online, signs a declaration provided
to the mortgage applicant, and the account is converted before completion.
Manage online, in branch, or by phone.

**Key terms & notes.**

- The Legal Charge is over the **deposit balance only**, not the interest
  earned.
- Lloyds gives **£300 cashback** towards independent legal advice (which
  the saver should obtain before opening).
- Worked example: £20,000 initial deposit at 5.00% gross → £23,152.50
  after 36 months (assumes no withdrawals by Lloyds to cover mortgage
  arrears).
- T&Cs PDF: `lend-a-hand-fixed-savings-account-conditions.pdf`.

**Source.** `pages/savings__lend-a-hand.md`.

### 3.10 Cross-referenced ISA products

These accounts appear in the Lloyds comparison tables but did not have
standalone product pages in the source scrape. They are summarised here
for completeness, with rates as published on the savings hub.

**Cash ISA Saver.** Variable-rate instant-access cash ISA. Up to 1.00%
AER / tax-free variable, balance-tiered (same band as Easy Saver: 0.75% /
0.90% / 1.00%). Extra **+0.20% AER / tax-free** if the holder already has
a Club Lloyds, Lloyds Premier, or Private Banking current account. Min
£1, 1-year term then converts to Instant Cash ISA, unlimited withdrawals,
open to anyone.

**Club Lloyds Advantage ISA Saver.** Same withdrawal-conditional
structure as Club Lloyds Advantage Saver but in tax-free ISA form. **2.75%
AER / 2.72% tax-free variable**, monthly interest, if 3 or fewer
withdrawals; **0.65% AER / tax-free** if 4 or more. Min £1, 1-year term
then converts to Instant Cash ISA. Club Lloyds / Lloyds Premier customers
only.

**1 Year Fixed Rate Cash ISA.** **4.00% AER / tax-free fixed.** Extra
**+0.30% AER / tax-free** for Lloyds Premier current account holders
whose Premier account has been open for ≥8 days. Choose monthly or
end-of-term interest. Min £500, 1-year term. Withdrawals only by
closure or transfer; charges apply.

**2 Year Fixed Rate Cash ISA.** **4.50% AER / tax-free fixed.** Choose
monthly or yearly interest. Min £500, 2-year term. Withdrawals only by
closure or transfer; charges apply.

**Junior Cash ISA.** Children's ISA. **2.35% AER / tax-free variable.**
Interest paid yearly. Min £1, runs until the child's 18th birthday, then
becomes an adult Cash ISA Saver. **No withdrawals until the child's 18th
birthday.**

**Instant Cash ISA.** Default rollover destination for matured cash
ISAs. Cannot be applied for directly. Same tiered structure as Easy
Saver / Standard Saver: 0.75% / 0.90% / 1.00% AER tax-free variable,
applied to full balance. Min £1, no end date, unlimited withdrawals.

**Smart Start.** Children's product for **11–15-year-olds** that
combines a current account and a savings pot. Savings rate: **2.25% AER
/ 2.23% gross variable** on £1–£1,000; **0.75% AER / gross variable** on
the excess above £1,000. Interest paid monthly on the savings pot only.
Requires the parent / guardian to hold a Lloyds current account and be
registered for online banking. At the child's 18th birthday, the savings
pot becomes an adult Easy Saver and the spending account becomes a
Classic Account.

For ISA concepts (allowance, top-ups, transfers, tax treatment), see §6.
For the Cash ISA Saver's appearance under the Club Lloyds umbrella (it
gets a rate uplift for Club Lloyds / Premier holders despite not being a
Club-only product), see §4.5.

---

## 4. Comparison tables

> These tables are reproduced from the Lloyds savings hub pages. Rates and
> terms are also restated on each product page above; product pages are
> the authoritative source if any discrepancy arises.

### 4.1 Master comparison — every personal savings account

From the Lloyds savings hub at `/savings.html`.

| Account | Interest (AER) | Min deposit | Term | Withdrawals | Eligibility |
| --- | --- | --- | --- | --- | --- |
| Club Lloyds Advantage ISA Saver | Up to 2.75% AER / 2.72% tax-free variable | £1 | 1 year | Higher rate if ≤3 withdrawals/year; 4+ triggers lower rate from month of 4th withdrawal to year end | Club Lloyds or Lloyds Premier customers only |
| Cash ISA Saver | Up to 1.00% AER / tax-free variable. +0.20% AER / tax-free if you already have a Club Lloyds, Lloyds Premier or Private Banking current account. Tiered by balance. | £1 | 1 year | Unlimited | Anyone — no current account required |
| Club Lloyds Advantage Saver | Up to 2.75% AER / 2.72% gross variable | £1 | 1 year | Higher rate if ≤3 withdrawals/year | Club Lloyds or Lloyds Premier customers only |
| Club Lloyds Saver | Up to 1.20% AER / gross variable, tiered by balance | £1 | 1 year | Unlimited | Club Lloyds or Lloyds Premier customers only |
| Easy Saver | Up to 1.00% AER / gross variable, tiered by balance | £1 | 1 year | Unlimited | Open up to 5 Easy Saver accounts |
| Child Saver | Up to 2.25% AER / 2.23% gross variable, tiered by balance | £1 | Until child's 16th birthday | Unlimited | Children |
| Smart Start | Up to 2.25% AER / 2.23% gross variable, tiered by balance | £1 | Until child's 18th birthday | Unlimited | For 11–15-year-olds; parent / guardian must have a Lloyds current account and be registered for online banking |
| Club Lloyds Monthly Saver | 6.25% AER / gross fixed | £25 – £400 each month | 1 year | Unlimited | Club Lloyds or Lloyds Premier customers only |
| Monthly Saver | 5.25% AER / gross fixed | £25 – £250 each month | 1 year | Unlimited | Lloyds current account holders |
| 1 Year Fixed Rate Cash ISA | 4.00% AER / tax-free fixed. +0.30% AER / tax-free if Lloyds Premier current account open ≥8 days. | £500 | 1 year | None — closure / transfer only | — |
| 2 Year Fixed Rate Cash ISA | 4.50% AER / tax-free fixed | £500 | 2 years | None — closure / transfer only | — |
| Junior Cash ISA | 2.35% AER / tax-free variable | £1 | Until child's 18th birthday | None until child's 18th birthday | Children |
| Online Fixed Bond | 1-yr: 3.80% AER / gross fixed (+0.50% AER / gross with Lloyds Premier current account open ≥8 days). 2-yr: 4.30% AER / gross fixed. | £500 | 1 or 2 years | None — closure only | — |
| Lend a Hand Fixed Savings Account | 5.00% AER / gross fixed | 10% of property price | 3 years | None or early closure | Pairs with Lend a Hand mortgage; you or the mortgage applicant must have a Club Lloyds or Lloyds Premier current account |
| Standard Saver | Up to 1.00% AER / gross variable, tiered | £1 | No end date | Unlimited | Cannot apply directly — adult savings roll into this at end of term |
| Instant Cash ISA | Up to 1.00% AER / tax-free variable, tiered | £1 | No end date | Unlimited | Cannot apply directly — adult cash ISAs roll into this at end of term |

### 4.2 Instant-access accounts

From `/savings/instant-access.html`. "Instant access" and "easy access"
mean the same thing — flexible variable-rate accounts you can withdraw
from without locking your money away. In exchange for the flexibility,
rates are typically lower than fixed-rate accounts.

| Account | Rate (AER) | Min deposit | Term | Withdrawals | Notes |
| --- | --- | --- | --- | --- | --- |
| Club Lloyds Advantage ISA Saver | 2.75% AER / 2.72% tax-free variable if ≤3 withdrawals; 0.65% if ≥4. Monthly. | £1 | 1 year → Instant Cash ISA | Unlimited | Club Lloyds / Premier only |
| Cash ISA Saver | Tiered: 0.75% / 0.90% / 1.00% AER tax-free, +0.20% AER if Club Lloyds / Premier / Private Banking PCA. Variable, full-balance rate, twice-yearly interest. | £1 | 1 year → Instant Cash ISA | Unlimited | — |
| Club Lloyds Advantage Saver | 2.75% AER / 2.72% gross variable if ≤3 withdrawals; 0.65% if ≥4. Monthly. | £1 | 1 year → Standard Saver | Unlimited | Club Lloyds / Premier only |
| Club Lloyds Saver | Tiered: 0.95% / 1.10% / 1.20% AER, full-balance rate, monthly or yearly. | £1 | 1 year → Standard Saver | Unlimited | Club Lloyds / Premier only |
| Easy Saver | Tiered: 0.75% / 0.90% / 1.00% AER, full-balance rate, yearly. | £1 | 1 year → Standard Saver | Unlimited | Up to 5 accounts |
| Child Saver | 2.25% AER / 2.23% gross to £5,000; 0.75% on excess. Variable, monthly. | £1 | Until 16 → adult Easy Saver | Unlimited | — |
| Smart Start | 2.25% AER / 2.23% gross to £1,000; 0.75% on excess. Variable, monthly. | £1 | Until 18 → adult Easy Saver | Unlimited | 11–15-year-olds |
| Club Lloyds Monthly Saver | 6.25% AER / gross fixed. Yearly interest. | £25–£400/mo | 1 year → Standard Saver | Unlimited | Club Lloyds / Premier only |
| Monthly Saver | 5.25% AER / gross fixed. Yearly interest. | £25–£250/mo | 1 year → Standard Saver | Unlimited | — |
| Standard Saver | Tiered: 0.75% / 0.90% / 1.00% AER, full-balance rate. | £1 | No end date | Unlimited | Rollover only |
| Instant Cash ISA | Tiered: 0.75% / 0.90% / 1.00% AER tax-free, full-balance rate. | £1 | No end date | Unlimited | Rollover only |

### 4.3 Fixed-rate accounts

From `/savings/fixed-rate.html`. Fixed-rate accounts lock your money away
for a defined term (typically 1–3 years) at a guaranteed rate. The
trade-off is reduced access — withdrawals are usually prohibited or
penalised.

| Account | Rate (AER) | Min deposit | Term | Withdrawals | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 Year Fixed Rate Cash ISA | 4.00% AER / tax-free fixed. +0.30% AER / tax-free with Lloyds Premier current account open ≥8 days. Monthly or end-of-term interest. | £500 | 1 year → Instant Cash ISA | Closure or transfer only; charges apply | — |
| 2 Year Fixed Rate Cash ISA | 4.50% AER / tax-free fixed. Monthly or yearly interest. | £500 | 2 years → Instant Cash ISA | Closure or transfer only; charges apply | — |
| Online Fixed Bond | 3.80% AER / gross fixed 1-yr (+0.50% AER / gross with Lloyds Premier current account open ≥8 days); 4.30% AER / gross fixed 2-yr. Yearly interest. | £500 | 1 or 2 years → Standard Saver | Closure only; 90 days' gross interest penalty on 1-yr, 180 days' on 2-yr | — |
| Lend a Hand Fixed Savings Account | 5.00% AER / gross fixed. Yearly interest. | 10% of property price | 3 years → Standard Saver | None while held as security for the Lend a Hand mortgage | Pairs with Lend a Hand mortgage; Club Lloyds / Premier current account required for you or the mortgage applicant |
| Standard Saver | Tiered: 0.75% / 0.90% / 1.00% AER variable, full-balance rate. | £1 | No end date | Unlimited | Rollover only |
| Instant Cash ISA | Tiered: 0.75% / 0.90% / 1.00% AER tax-free variable, full-balance rate. | £1 | No end date | Unlimited | Rollover only |

### 4.4 Children's accounts

From `/savings/childrens.html`.

| Account | Rate (AER) | Min deposit | Term | Withdrawals | Notes |
| --- | --- | --- | --- | --- | --- |
| Smart Start | 2.25% AER to £1,000; 0.75% on excess. Variable, monthly. Savings pot only. | £1 | Until 18 → adult Easy Saver (savings) + Classic Account (spending) | Unlimited | 11–15 only; needs parent / guardian Lloyds current account + online banking |
| Junior Cash ISA | 2.35% AER / tax-free variable, yearly interest. | £1 | Until 18 → adult Cash ISA Saver | None until 18 | — |
| Child Saver | 2.25% AER to £5,000; 0.75% on excess. Variable, monthly. | £1 | Until 16 → adult Easy Saver | Unlimited | — |
| Standard Saver | Tiered: 0.75% / 0.90% / 1.00% AER variable, full-balance rate. | £1 | No end date | Unlimited | Rollover only |

### 4.5 Club Lloyds savings accounts

From `/savings/club-lloyds.html`. Club Lloyds is a packaged current
account proposition; these savings products carry preferential rates only
available to Club Lloyds and Lloyds Premier current account customers
(except Cash ISA Saver, which is open to anyone but earns a 0.20% AER
uplift for Club Lloyds / Lloyds Premier / Private Banking holders).

| Account | Rate (AER) | Min deposit | Term | Withdrawals | Eligibility |
| --- | --- | --- | --- | --- | --- |
| Club Lloyds Advantage ISA Saver | 2.75% AER / 2.72% tax-free variable if ≤3 withdrawals; 0.65% if ≥4. Monthly. | £1 | 1 year → Instant Cash ISA | Unlimited | Club Lloyds / Lloyds Premier only |
| Club Lloyds Advantage Saver | 2.75% AER / 2.72% gross variable if ≤3 withdrawals; 0.65% if ≥4. Monthly. | £1 | 1 year → Standard Saver | Unlimited | Club Lloyds / Lloyds Premier only |
| Club Lloyds Saver | Tiered: 0.95% / 1.10% / 1.20% AER variable, full-balance rate, monthly or yearly. | £1 | 1 year → Standard Saver | Instant | Club Lloyds / Lloyds Premier only |
| Club Lloyds Monthly Saver | 6.25% AER / gross fixed, yearly interest. | £25–£400/mo | 1 year → Standard Saver | Instant | Club Lloyds / Lloyds Premier only |
| Cash ISA Saver | Tiered: 0.75% / 0.90% / 1.00% AER tax-free variable. +0.20% AER if you have a Club Lloyds / Lloyds Premier / Private Banking PCA. Monthly or yearly. | £1 | 1 year → Instant Cash ISA | Instant | Anyone; extra rate for eligible PCA holders |
| Standard Saver | Tiered, variable, full-balance rate, frequency carried over. | £1 | No end date | Instant | Rollover only |
| Instant Cash ISA | Tiered tax-free variable, full-balance rate. | £1 | No end date | Instant | Rollover only |

The Club Lloyds proposition also extends to a mortgage rate discount and
"Lifestyle Benefits" — these sit outside the savings scope.

### 4.6 Joint savings accounts

From `/savings/joint-savings-account.html`. Online applications **must
start in a sole name**; once opened, an account can be made joint in a
branch or over the phone. Not every Lloyds savings account is
joint-eligible — cash ISAs, the Advantage Saver / Advantage ISA Saver,
Lend a Hand, and children's accounts are not listed as joint-eligible.

Joint-eligible accounts opened online:

| Account | Min deposit | Withdrawals | Interest paid | Access |
| --- | --- | --- | --- | --- |
| Club Lloyds Saver | £1 | Instant | Yearly or monthly | Online banking, Telephone Banking, in a branch |
| Club Lloyds Monthly Saver | £25 – £400 / month | Instant | Yearly | Online banking, Telephone Banking, in a branch |
| Monthly Saver | £25 – £250 / month | Instant | Yearly | Online banking, Telephone Banking, in a branch |
| Easy Saver | £1 | Instant | Yearly | Online banking, Telephone Banking, in a branch |
| Fixed Bond | £2,000 | None — closure only; charges apply | Yearly or monthly | Telephone Banking, in a branch |

**Eligibility to add a second name to an existing account.** The person
being added must be aged 16+ and have a Lloyds current account — except
for the Online Fixed Bond and Easy Saver, which do not require the second
holder to have a Lloyds current account.

**Process.**

1. Open the account in your sole name (online, app, branch, or phone).
2. Convert to joint by booking a branch appointment (~60 minutes; both
   parties must attend with photo ID and any debit card) or by calling to
   apply for a joint savings account.

**Caveats.** Either holder can close the account in branch, but Lloyds
may freeze individual instructions if it becomes aware of a dispute
between the holders.

---

## 5. Savings concepts & terminology

> The conceptual layer the RAG should consult when a user asks "what does
> X mean?". Every definition here is consistent across every product page
> on the Lloyds site — the canonical versions live here.

### 5.1 AER — Annual Equivalent Rate

**AER** stands for **Annual Equivalent Rate**. It shows what you would
earn in interest on savings over a year if interest were paid and
compounded once per year. When shopping for a savings account, AER lets
you compare different accounts on a like-for-like basis even if they pay
interest at different frequencies.

**What AER includes and excludes.**

- **Includes** the effect of compound interest — interest earned on
  interest already paid.
- **Excludes** any fees and charges associated with accessing or
  managing the account.

**AER worked example.** £2,000 deposited at 2% AER, compounded annually:

| Year | Interest | Total interest | Balance |
| --- | --- | --- | --- |
| 1 | £40.00 | £40.00 | £2,040.00 |
| 2 | £40.80 | £80.80 | £2,080.80 |
| 3 | £41.61 | £122.41 | £2,122.41 |
| 4 | £42.44 | £164.85 | £2,164.85 |
| 5 | £43.29 | £208.16 | £2,208.16 |

**AER vs gross interest.** Gross interest is the rate before tax and
before compounding. If a bank compounds interest more than once per
year, the AER will be **higher** than the gross interest rate; the more
frequently it compounds, the greater the difference.

**AER vs APR.** APR (Annual Percentage Rate) is used for **borrowing**
(loans, mortgages, credit cards) — the rate of interest charged. AER is
used for **savings** — the rate of interest received.

### 5.2 Gross rate

The **gross rate** is the rate of interest paid before tax and before
the effect of compounding. It's the "headline" rate used by HMRC for
reporting purposes. Where Lloyds lists both AER and gross rates (e.g.
2.75% AER / 2.72% gross on Club Lloyds Advantage Saver), the AER is
slightly higher because monthly compounding is folded in.

### 5.3 Tax-free rate

A **tax-free rate** is the rate of interest payable on an account whose
interest is exempt from UK income tax — typically a cash ISA. Tax-free
interest does not count against your Personal Savings Allowance (see
§6.4).

### 5.4 Variable rate vs fixed rate

- **Variable rate.** Can change after opening. Lloyds may change a
  variable rate when the Bank of England base rate changes (see §5.5),
  but base rate is only one of several factors Lloyds considers. **If
  Lloyds lowers a variable rate, customers are written to**; if Lloyds
  raises a variable rate, customers are **not** written to.
- **Fixed rate.** Locked in for the account's term. **Not affected by
  base-rate changes** during the fixed term.

### 5.5 Bank of England base rate (Bank Rate)

The **base rate** (also called Bank Rate) is set by the Bank of England.
It influences the interest rates set by banks and other financial
institutions. The Bank of England reviews the base rate regularly and
can raise or lower it at any time.

**Most recent change (as of the scrape date).** On **18 December 2025**
the Bank of England cut the base rate by 0.25 percentage points, from
**4.00% to 3.75%.**

**How a base-rate change affects a Lloyds account.**

- **Fixed-rate accounts:** not affected during the fixed term.
- **Variable-rate accounts:** rate may change after a Lloyds review.
  Lloyds writes to customers when lowering a variable rate; it does not
  write when raising one.
- **If base rate falls to 0% or below:** Lloyds keeps rates under
  review. Fixed accounts still unaffected.

To check your current rate, log into online banking or the app, or look
up the rates and charges PDFs in Lloyds' legal information.

### 5.6 "Per annum"

**Per annum** means **each year**. Other ways to say it: annually,
yearly, or over 12 months. Lloyds uses "per annum" interchangeably with
"a year" when describing interest rates.

Example: £1,000 at 3% per annum earns £30 of interest after one year.
If the interest is paid monthly, the rough monthly equivalent is £30 ÷
12 ≈ £2.50 per month (actual compounding gives slightly different
results — AER captures the difference).

### 5.7 Lump sum

A **lump sum** is a one-off payment, rather than a series of
instalments. Common sources include:

- Employer bonus
- Gift from a friend or relative
- Pension cash-in
- Redundancy payout
- Sale of a house, car, or other asset
- Lottery, premium bonds, or competition win
- Inheritance

A lump sum can also be built up by paying into a savings or investment
account over time.

What you can do with a lump sum:

- **Tackle debts** (overdrafts, loans, credit cards, mortgage
  overpayments).
- **Spend** (e.g. car, home improvements).
- **Save** (cash ISA, fixed-rate, or instant-access account).
- **Invest** (share dealing, Ready-Made Investments, Share Dealing
  ISA) — best for longer-term goals to ride out market fluctuations.

**Tax implications of a lump sum.**

- **Pension lump sums:** up to 25% can usually be taken tax-free; tax
  may apply to the remainder.
- **Employer lump sums:** usually taxed at source; you may still need
  to self-assess if other income (like savings interest) isn't fully
  captured by PAYE.
- **Capital Gains Tax (CGT):** may apply when selling shares not held
  in an ISA, business assets, cryptoassets, or a primary residence
  used for business / let / very large. Has an annual tax-free
  allowance. Does **not** apply to ISAs, gifts to spouse / charity, UK
  gilts, premium bonds, or prize / lottery money.
- **Inheritance Tax (IHT):** paid by the estate's executor before
  distribution. Beneficiaries don't normally pay tax on what they
  inherit, but if the inheritance is then saved or invested, the
  interest or returns it generates are taxable.
- **Foreign income:** depending on residency status, UK income tax may
  apply.

### 5.8 Common savings-account fields

The product schema used throughout §3 uses these field names
consistently:

- **AER / gross / tax-free** — see §§5.1–5.3.
- **Variable / fixed** — see §5.4.
- **Tier band** — bands of balance with different rates. Lloyds applies
  the band rate to the **full balance**, not just the portion above the
  band threshold.
- **Term** — how long the account runs before maturing or being
  reviewed.
- **Maturity** — the point at which a fixed-term account ends. Default
  rollover destinations are Standard Saver (for non-ISA) and Instant
  Cash ISA (for cash ISAs).

---

## 6. ISAs & tax

### 6.1 What an ISA is

An **Individual Savings Account (ISA)** is a tax-efficient version of a
savings or investment account. Any interest earned or gains made within
an ISA are not subject to UK income tax or UK Capital Gains Tax.

**Four types of ISA** are available in the UK:

- **Cash ISA** — a savings account with tax-free interest.
- **Stocks and shares ISA** — holds investments with tax-free gains
  and income.
- **Lifetime ISA** — for first-home purchase or later life; up to
  £4,000 per year with a 25% government bonus on top.
- **Innovative finance ISA** — peer-to-peer lending; higher risk,
  higher potential returns.

You can subscribe to all four types in lots of combinations, as long as
you do not exceed the annual ISA subscription limit.

**Lloyds offers Cash ISAs and Stocks and Shares ISAs.** Lloyds does not
currently offer Lifetime, Innovative Finance, or new Help to Buy ISAs
(but existing Help to Buy ISA holders can benefit until November 2030).

**Eligibility.** Adult ISAs require you to be 18+ and a UK resident for
tax purposes. Crown employees living abroad (e.g. diplomats, armed
forces) can also apply.

### 6.2 ISA allowance

The **annual ISA allowance** is set by the UK government and applies to
each tax year (6 April to 5 April of the following year). It is the
combined limit on what you can pay into all your ISAs.

**For the current tax year:**

- **Adult ISA allowance: £20,000** per person.
- **Junior ISA allowance: £9,000** per child.
- **Lifetime ISA sub-limit: £4,000** per year (counts towards the
  £20,000 adult allowance).

**How the allowance can be split.** You can divide the £20,000 across
different ISA types within the limits. Example splits:

| Cash ISA | Stocks and Shares ISA | Lifetime ISA | Innovative Finance ISA | Total |
| --- | --- | --- | --- | --- |
| £20,000 | £0 | £0 | £0 | £20,000 |
| £0 | £16,000 | £4,000 | £0 | £20,000 |
| £10,000 | £10,000 | £0 | £0 | £20,000 |

**Per-provider rules.**

- With Lloyds, you can pay into **only one cash ISA per tax year**.
- You can invest in more than one stocks and shares ISA (including
  ones held outside Lloyds).
- You can split your allowance across more than one ISA provider,
  provided you don't pay into more than one Lifetime ISA, Innovative
  Finance ISA, or Help to Buy ISA in the same tax year, and the total
  doesn't exceed the annual allowance.

**Reset and "use it or lose it".** The allowance resets at the start of
each tax year in early April. **Unused allowance does not roll over** —
if you don't use it by 5 April, you lose it for that tax year.

**Exceeding the allowance.** It's your responsibility to manage your ISA
savings and declare any taxable income to HMRC. If you over-subscribe,
you can resolve it yourself by withdrawing the excess; otherwise, HMRC
will contact you (all ISA activity is reported to HMRC by your bank).

**Help to Buy ISA.** Counts as a cash ISA — you can have one or the
other, not both. You can transfer an existing Help to Buy ISA held
elsewhere to Lloyds. The Help to Buy ISA scheme is closed to new
applicants; existing holders can continue to benefit up to November
2030.

### 6.3 Topping up an existing ISA

You can top up an existing Lloyds ISA via mobile app, online banking,
or phone, up to the current tax year's ISA allowance.

**Mobile app steps.**

1. Tap the three-dot menu next to your ISA, then **Top up ISA**.
2. Select the account you'd like to move money from. Enter the amount
   and tap **Continue**.
3. Check the details and tap **Confirm**.

**Online banking steps.**

1. Select **Top up ISA** in the account section.
2. Select **Change this** to choose the source account.
3. Enter the amount and select **Continue**.
4. Check the details and select **Make transfer**.

**If you don't bank online,** call Lloyds or use in-person banking.

**Top-up rules by ISA type.**

- **Variable ISAs.** Regular payments, lump sums, or ad-hoc top-ups
  any time up to the £20,000 tax-year limit.
- **Help to Buy ISA.** Save up to **£200 per month** by standing
  order.
- **Fixed Rate Cash ISA.** Top-ups allowed only within **30 days of
  opening**, up to the tax-year limit.
- **Fixed Rate Cash ISA opened before 2 June 2025.** Can continue to
  accept contributions up to the current tax-year limit, even outside
  the 30-day window.

### 6.4 Personal Savings Allowance (PSA)

The **Personal Savings Allowance** is the amount of interest you can
earn on **non-ISA** savings before UK income tax applies. It is set by
the government and depends on your annual income tax band.

| Tax band | Marginal rate | Personal Savings Allowance |
| --- | --- | --- |
| Basic rate | 20% | £1,000 |
| Higher rate | 40% | £500 |
| Additional rate | 45%+ | £0 (no PSA) |

**Starting rate for savings.** If your total income is below £17,570,
you may benefit from the **starting rate for savings** — up to **£5,000**
of tax-free interest. The £5,000 is reduced by £1 for every £1 of other
income above your Personal Allowance. If you earn between £12,571 and
£17,570, you may qualify for both the starting rate for savings and the
PSA.

**What the PSA covers (other than savings interest):**

- Interest from corporate bonds and government bonds.
- Interest distributions from authorised unit trusts, OEICs, and
  investment trusts.
- Income from peer-to-peer lending, trust funds, PPI payouts, life
  annuity payments, and some life insurance contracts.

**What the PSA does not cover.** ISAs — interest earned within an ISA is
free from UK income tax and does not count against the PSA. The ISA
subscription limit of £20,000 is separate from the PSA.

**Reporting and paying tax on interest.** Banks report all interest to
HMRC at the end of each tax year. If you're employed or receive a
pension, HMRC may change your tax code to collect any tax automatically.
If you complete a Self-Assessment tax return, declare all streams of
income (including savings interest). If you've overpaid, you can reclaim
tax on your Self-Assessment or by submitting form R40 from `gov.uk`.

You report **all** your interest to HMRC, not just the portion above
your allowances — it's HMRC's job to calculate the tax due.

### 6.5 Tax on interest

The Lloyds explainer "Tax and your Personal Savings Allowance" appears
twice on the site — once at `/help-and-guidance/personal-savings-allowance.html`
and once at `/help-and-guidance/tax-on-interest.html` — with identical
content. See §6.4 for the canonical version.

### 6.6 Save or invest? — a tax-aware decision frame

Cash savings and investments can both have a place in a portfolio. The
choice depends on three questions: do you need regular access, how much
risk are you comfortable with, and what's your time horizon?

**Saving is generally better for:**

- Short-term goals (under 5 years).
- An emergency fund.
- Predictable, low-risk growth.

**Investing is generally better for:**

- Medium-to-long-term goals (5 years or more).
- Growing money to outpace inflation.
- Goals where you can ride out market fluctuations.

**A Lloyds-published worked comparison** (over 10 years, 2015–2025):

- £1,000 invested in the **S&P World Index (GBP)** in 2015 was worth
  approximately **£2,659** in 2025 (~165.9% total return). Source: S&P
  Dow Jones Indices; excludes fees, dividends and reinvestment.
- £1,000 in a **typical savings account** in 2015 was worth
  approximately **£1,229** in 2025 (~22.9% total return). Source:
  MoneyFacts, 12-month Fixed Non-ISA rates, January 2025.

**Important caveat.** Past performance is not a reliable indicator of
future performance. The value of investments and the income from them
can fall as well as rise; you may get back less than you invest.

**Inflation.** Inflation can erode the real value of cash savings over
time. The "real rate of return" is nominal growth adjusted for
inflation.

**Pre-save / pre-invest checklist** (from Lloyds' guidance):

1. Clear high-interest debt first.
2. Build an emergency fund — typically held in an instant-access
   account.
3. Save or invest for goals, choosing the account type that matches the
   time horizon and risk tolerance.

You can hold multiple ISAs across types. ISAs can be transferred between
providers or converted between Lloyds ISA types — Lloyds does not charge
for transfers.

---

## 7. Safety & regulation

### 7.1 FSCS protection (How safe are my savings?)

The **Financial Services Compensation Scheme (FSCS)** pays compensation
if you lose money when a bank or other financial services provider goes
out of business. It is the last-resort safety net for retail customers
of FCA-regulated UK financial firms.

**Headline figures (eligible deposits).**

- Up to **£120,000 per person, per FCA-registered banking institution.**
- For a **joint account: £240,000 in total** (£120,000 per account
  holder).
- Current account and savings account at the **same bank**: combined
  £120,000 limit, not separate limits.

**What is covered.** The FSCS actively protects money in UK-regulated
**savings accounts, cash ISAs, and current accounts** held with banks,
building societies, and credit unions regulated in the UK.

**Lloyds-specific.** Lloyds Bank is authorised by the Prudential
Regulation Authority and regulated by the FCA and PRA. **All Lloyds
savings, current accounts, and ISAs are FSCS-covered.**

**What is _not_ covered (or covered differently).**

- **European banks operating in the UK under a passport scheme** are
  usually regulated in their home country, with typical cover of
  **€100,000** under a European scheme rather than the FSCS.
- **Offshore savings** — the FCA usually does not regulate savings held
  offshore. Money held in the Isle of Man or outside Europe is unlikely
  to be FSCS-protected. Ask your bank where your savings are held if
  you're not sure.
- **Larger businesses** cannot claim. The FSCS compensates individual
  account holders and small businesses with a turnover below a certain
  limit.

**Multiple brands inside one banking group.** Each separate institution
registered with the FCA has its own £120,000 limit. But not all banks
have separate registrations — some banks share a single FCA
registration with a sister brand and therefore share a single £120,000
limit. The FCA publishes a list of which companies own which banks. If
you have more than £120,000 in savings and want full FSCS protection,
consider splitting it across separately-registered institutions.

**Other FSCS limits.** The FSCS covers more than deposits, but with
different limits:

| Product | FSCS limit |
| --- | --- |
| Eligible deposits (savings, current, cash ISA) | £120,000 per person, per banking institution |
| Investments | £85,000 |
| Mortgage advice and arrangement services | £50,000 |
| Compulsory general insurance (e.g. third-party motor) | 100% of the claim |
| Most other insurance products (life, home, health) | 90% of the claim |
| Insurance advice and arrangement services | 90% of the claim |

**How to claim.** If your bank fails, the FSCS pays compensation
automatically. If your complaint is about how a firm has treated you
(rather than the firm failing), try resolving it with the firm first,
then escalate to the Financial Ombudsman.

For the full FSCS information, see `fscs.org.uk`. Lloyds also publishes a
"Protecting your money" guide (PDF) and an FSCS Information Sheet.

### 7.2 Saving with Lloyds whilst overseas (non-UK residents)

**Lloyds does not open new savings accounts for non-UK residents.**
Existing variable savings accounts can stay open, but with restrictions.

**Definition of a non-UK resident** (for Lloyds savings purposes):
anyone residing **outside the UK, including the Isle of Man and the
Channel Islands.**

**Exception:** Crown Employees posted overseas (e.g. British Armed
Forces, UK Public Officials) are classified as living in the UK.

**Why.** Lloyds focuses its resources in the UK because of varied legal
and regulatory requirements across overseas jurisdictions.

**What you can and cannot do.**

| Action | Allowed for a non-UK resident? |
| --- | --- |
| Open a new Lloyds savings account | **No** |
| Switch product (i.e. open a new one and close the old) | **No** |
| Renew a fixed-term account at maturity | **No** — move funds to the post-maturity product or another existing Lloyds account |
| Make withdrawals from an existing variable account | Yes, subject to account T&Cs |
| Make deposits to an existing variable account | Yes — except for fixed-term deposits and ISAs |
| Transfer a variable cash ISA to another Lloyds current or savings account | Yes, while permitted by the account's T&Cs |

**Children's accounts.** Same rules apply, except that when a Junior ISA
child turns 18 an adult ISA may be opened.

**What happens if a non-UK resident opens a new account or changes a
fixed-term deposit at maturity (other than by adding accrued interest):**
the account is closed and the balance is returned by **sterling
cheque**, with a confirmation letter to the primary overseas address.

**Correspondence.** All correspondence (statements, notification letters,
interest certificates, cards) is sent to the registered overseas
primary address.

For further help, call Lloyds via the contact us page.

---

## 8. Planning & decision guides

### 8.1 Plan your savings (and "Understanding savings")

The Lloyds URLs `/savings/help-and-guidance/plan-your-savings.html`,
`/savings/help-and-guidance/understanding-savings.html`,
`/savings/help-and-guidance.html`, and
`/savings/existing-customer-information.html` all serve the same
"Savings support" hub page — a landing page that signposts the deeper
explainers. No unique long-form planning article lives at those URLs.

The hub groups its links under five headings:

- **Manage account** — set up a standing order, rename an account, joint
  savings, find your interest rate, track down an unclaimed / dormant
  account.
- **Tax-efficient savings** — Personal Savings Allowance (§6.4), ISAs
  explained (§6.1), transfer an ISA, ISA maturity.
- **Renew and close** — fixed-term reinvestment (§9.2), renew a
  variable-rate account (§9.3), close a savings account (§9.1), what
  does "per annum" mean (§5.6).
- **Get more from your money** — Save the Change (§10.1), savings
  calculators (§10.2), guide to inflation, save or invest? (§6.6).
- **Explore your options** — Cash ISAs, Share Dealing ISAs.

The substantive planning content lives in the next two sections (§8.2
on savings tips and §6.6 on save-or-invest).

### 8.2 Savings tips

Lloyds' published tips for building a savings habit fall into four
clusters: understand your spending, grow your savings, reduce your
spending, and the golden rules.

**Understand your spending.** The first step to a savings plan is
seeing what you spend on. Look at your bank statements — from large
items (mortgage, rent, car repayments) to small ones (your morning
coffee). Lloyds **Spending Insights** breaks down current-account
spending by category to help spot patterns.

**Ways to grow your savings.**

- **Switch providers and haggle deals** — comparison sites, or
  negotiate with your existing provider, can reduce broadband and
  similar fixed costs. Watch for early-cancellation fees that exceed
  the savings. **Upcoming Payments** in the Lloyds app shows payments
  due in the next 31 days.
- **Combine debts.** Pay off existing debt before focusing on savings.
  Debt consolidation can simplify multiple borrowings; once a debt is
  cleared, redirect the same monthly payment into a savings pot.
- **Cancel unused subscriptions** — use the subscription management
  tool in the Lloyds mobile banking app.
- **Meal planning** reduces food waste and impulse spending. A weekly
  £20 takeaway-and-wine habit, redirected to savings, becomes
  **£1,040 per year**.
- **Check benefits entitlement** at gov.uk — having children, being
  married, or working from home regularly could qualify you.
- **Sell unwanted items** online or at car boot sales.

**Ways to reduce spending.**

- Reduce gifting stress (gift exchanges, charity gifts, agreed budgets
  with friends and family).
- Buy second hand for clothes, books, household items, refurbished
  electronics.
- Wait for sales and discounts (e.g. after Christmas).
- Pause spending on "wants" — don't replace a phone that still works.
- Switch shopping habits (cheaper supermarket, late-evening
  reduced-price items).
- Try a 24-hour no-spend day.

**The golden rules.**

- **Build an emergency fund** equivalent to **three months' salary** as
  a rainy-day cushion.
- Use the **50/30/20 rule**: 50% of monthly pay to essentials (bills,
  mortgage, rent), 30% to fun, 20% to savings or paying off debts.

**Stay motivated.** Even small saving is better than nothing. £1 a day
saves £365 in a year. Allow yourself occasional fun spending and set a
specific goal of any size.

### 8.3 Should I save or invest?

See §6.6 — the save-or-invest framework is documented there, including
the Lloyds-published 10-year cash-vs-investing comparison (£1,000 →
£2,659 invested vs £1,000 → £1,229 saved over 2015–2025).

---

## 9. Managing your account

### 9.1 Closing a savings account

You can close a Lloyds savings account online if **three conditions** are
met:

1. Balance is **£5 or less**.
2. You have another Lloyds account to transfer the closing balance to.
3. The account has a **variable** interest rate.

A **Help to Buy ISA** can be closed online if its balance is **£15,000
or less** and you have a Lloyds current account to transfer to. An ISA
closure statement is emailed once closed.

**Mobile app steps.**

1. Log in and select the three dots next to the account you want to
   close.
2. Select **Close account** from the drop-down menu.
3. If money is left, choose which account to transfer it to.

**Online banking steps.**

1. Log in and select **More actions** next to the account.
2. Select **Account Services**, then **Close account**.
3. If money is left, choose where to transfer it.

The account is fully closed the day after the request — when it
disappears from the accounts overview page. Any remaining interest is
calculated by Lloyds and transferred with the balance within 24 hours.
A closing-balance statement appears on screen and can be printed or
saved.

**Why an account might not be closable online.**

- Periods of inactivity.
- Restrictions on the account.
- **Early-closure charges**. Fixed-rate and monthly saver accounts
  typically have charges; you must visit a branch so the charges can be
  discussed.

**Closure by written request** (if you can't go to a branch). The
letter must include:

- What you want to do (close the account).
- The sort code and account number.
- Clear transfer instructions — to an internal Lloyds account, an
  external account, or by cheque.
- The signature of the account holder.

If the account has **over £10,000**, send certified copies of
photographic ID (certified by a solicitor). From the date of posting,
allow **at least 5 working days for a transfer** to another account, or
**10 working days for a cheque**. Lloyds **cannot** action written
requests to send money to a third-party account if it doesn't hold the
account holder's signature on file.

**Postal address for closures.** Lloyds, The Green Building, Leeds,
LS78 1LB.

**Joint accounts.** Can be closed online unless both holders have
previously requested that both must sign to authorise changes.

**Balance over £5.** Transfer money out so the balance is £5 or less,
then close online.

**Account limits.** Lloyds caps how many of the same account you can
have (e.g. up to **5 Club Lloyds Saver** accounts; only **1 Club Lloyds
Monthly Saver per 12 months**). If you're at the limit, you may have to
wait until a closed account fully disappears (the day after closure)
before opening another.

**Help to Buy ISA over £15,000 or no Lloyds current account.** Close in
branch. Moving the balance to a non-ISA account before closure causes
loss of tax-free status.

### 9.2 Fixed-rate maturity

When a fixed-rate savings account or fixed cash ISA reaches the end of
its term, you can give Lloyds maturity instructions online from **16
days before the maturity date**.

**Three reinvestment options.**

1. Move all your money into a new fixed term.
2. Move all your money and add more.
3. Take some out and move the rest.

You can also close the account at maturity instead.

**Default behaviour if you do nothing.**

- A **Fixed Rate Cash ISA** automatically changes to an **Instant Cash
  ISA** on the maturity date.
- An **Online Fixed Bond** automatically changes to a **Standard Saver**
  on the maturity date.

Both defaults are easy-access variable-rate accounts with free deposits
and withdrawals.

**Joint accounts** cannot be handled online — call Lloyds or visit a
branch.

**Mobile app steps.**

1. Log in and go to **Apply**.
2. Select **Savings**, then **Fixed Savings Maturities**.
3. Select a new term or close your account. If selecting a new term,
   choose: move all your money; move all and add more; or take some
   out and move the rest.
4. Choose where you want your interest paid.
5. Review and confirm.

**Online banking steps.**

1. Log in and select the banner above your maturing account.
2. Select a new term or close your account (same three options).
3. Choose where interest is paid.
4. Review and confirm.

**What happens next.** Lloyds executes the chosen option on the
maturity date. You can log back in any time before the maturity date to
change the option. If the maturity date falls on a weekend or bank
holiday, Lloyds handles it on the next working day.

**Rate offer.** Lloyds posts a maturity letter **16 days before the
maturity date** that includes the personal interest-rate offer for a
new fixed term. If the maturity is within the next 16 days, the offer
can also be viewed in the app or online banking by following the steps
above.

**If your fixed account has already matured without instructions** — it
has rolled into the variable-rate default. You can leave it there, take
your money out, close it, or use the variable-rate renewal flow (§9.3)
to switch it to another product.

### 9.3 Variable-rate renewal

A variable-rate savings account can be renewed (changed) at any time;
you can choose from several account types and the new rate takes effect
immediately.

**Online banking steps.**

1. Log in, select the account you want to renew.
2. Choose **Renew savings account**.
3. Select your renewal option and follow the instructions.

If you don't bank online, call Lloyds or use in-person banking.

**Crossover with fixed-term products.** If you have a **fixed cash ISA
or Fixed Saver with 14 days or fewer left** of its fixed term, use the
fixed-rate maturity flow (§9.2) instead of variable-rate renewal.

**Key conceptual distinction.**

- **Fixed-rate maturity (§9.2):** defined maturity date, 16-day
  instruction window, default rollover behaviour to the matching
  variable-rate product.
- **Variable-rate renewal (§9.3):** no fixed end date, the account can
  simply be changed at any time, new rate immediate.

This is also how you switch a Standard Saver or Instant Cash ISA (the
default rollover destinations) to something else after a fixed-rate
account has matured.

---

## 10. Features & tools

### 10.1 Save the Change

**Save the Change®** is a Lloyds feature that **rounds up** Lloyds debit
card transactions to the nearest pound and transfers the change into a
nominated Lloyds savings account.

**How it works.**

1. You spend with your Lloyds debit card. Lloyds rounds the
   transaction up to the next whole pound — the difference is the
   "change".
2. The next working day, **provided you're in credit**, Lloyds
   transfers the **total accumulated change** to your chosen savings
   account.

**Eligibility.** Requires both:

- A personal Lloyds account with a Visa debit card.
- A Lloyds savings account to receive the change.

**Overdraft mechanics.** Before each transfer, Lloyds checks your
available credit balance, less any card transactions made but not yet
posted. If the transfer would tip the account into (or further into)
overdraft, the change is **not** moved.

**Joint accounts.** Change from **all joint account holders' debit cards**
is captured and must go to a **single agreed savings account**. All
holders must consent before signing up.

**Activate in the mobile banking app.**

1. Log in and type "Save the Change" in the search bar.
2. Select **Set up Save the Change**.
3. Select a personal account with a Visa debit card.
4. Select a savings account to receive the change.
5. Done. You can switch it off at any time.

**Activate in online banking.**

1. Log in and scroll down to **Products and Services**.
2. Select **Save the Change**.
3. Select a personal account with a Visa debit card.
4. Select a savings account.
5. Done.

**Cancel or change destination.** Use online banking. A separate PDF
(`Save the Change terms and conditions`, 220 KB) defines which current
and savings accounts are eligible.

**Excluded products.** ISAs are not eligible to receive Save the Change
transfers — the feature is for non-ISA savings accounts.

### 10.2 Savings calculators

Lloyds offers four free savings calculators on the public site. The
interactive widgets only function at the live URLs; this knowledge base
captures the guidance text around them. **All calculators are
nominal-only estimates and exclude interest earned over time.**

**1. Future-value calculator** (`/savings/savings-calculator/calculator-total.html`).
Inputs: existing savings (£), monthly contribution (£), saving period.
Output: estimated total at the end of the period (contributions plus
starting balance — no interest assumed).

**2. Timeline calculator** (`/savings/savings-calculator/calculator-time.html`).
Inputs: existing savings, monthly contribution. Output: how long until
you reach a target.

**3. Monthly-amount calculator**
(`/savings/savings-calculator/calculator-amount.html`). Inputs: savings
target, timeframe. Output: required monthly contribution.

**4. Emergency / rainy-day fund calculator**
(`/savings/savings-calculator/emergency-rainy-day-fund.html`). Inputs:
essential monthly outgoings (utilities, food, rent / mortgage),
existing savings. Output: a recommended buffer target and percentage of
target reached. Lloyds' published rule of thumb is **three months of
essential outgoings.**

**Saving vs borrowing framing.** Lloyds frames calculators as a
saving-vs-credit decision aid: if you can afford to wait, saving up is
often cheaper than borrowing because credit carries interest, fees, and
other charges.

---

## 11. Existing-customer information

### 11.1 Savings support hub for existing customers

The existing-customer hub renders the same "Savings support" landing
page covered in §8.1, with quick links to manage existing accounts:

- **Manage account:** set up standing order, rename account, joint
  savings (see §4.6), find your interest rate, track down a dormant
  account.
- **Tax-efficient savings:** Personal Savings Allowance (§6.4), ISAs
  explained (§6.1), transfer an ISA, ISA maturity.
- **Renew and close:** fixed-term reinvestment (§9.2), renew a
  variable-rate account (§9.3), close a savings account (§9.1).

### 11.2 Base-rate change communications

Lloyds publishes a dedicated page for existing customers explaining how
Bank of England base-rate changes affect their savings rates. The
substantive content is the same as the help-and-guidance base-rate
explainer (see §5.5) — the only addition is the headline announcement.

**Most recent announcement.** On **18 December 2025**, the Bank of
England decreased the base rate from **4.00% to 3.75%.**

**Rule for variable-rate accounts.** Lloyds considers the base rate
among other factors when setting its savings rates — there is no
automatic pass-through. Whenever the base rate changes, Lloyds reviews
its variable rates and may decide to change them. **If Lloyds decides
to lower a variable rate, the customer is written to. Increases are not
notified by letter.**

**Rule for fixed-rate accounts.** Not affected during the fixed term.

**Where to find your current rate.** Online banking, the mobile app, or
the savings rates and charges PDFs at
`/help-guidance/legal-information/rates-and-charges/savings.html`.

> Per-account rate-change tables (old rate → new rate, by product) are
> not on this page in the scrape — they live on the linked savings
> rates and charges PDFs, which are not part of this knowledge base.
> Refresh from those PDFs if account-level rate history is needed.

---

## 12. Current promotions (time-sensitive)

> Everything in this section is **explicitly date-stamped**. The RAG
> should be aware that promotions expire and should treat this section
> as the most time-sensitive in the document.

### 12.1 Switch and Save cashback offer (Jan–Sep 2026)

A "Get up to £1,200 cashback for saving" promotion ran on the savings
hub and on the Fixed Rate hub at the time of the scrape (May 2026).

**Promotion mechanics.**

- **Current Account Switch Service (CASS) window:** switch to an
  eligible Lloyds current account between **1 January 2026 and 30
  April 2026** using CASS.
- **Eligible savings account opening window:** open an eligible Lloyds
  savings account between **24 February 2026 and 31 May 2026.**
- **Deposit requirement:** pay in at least **£5,000** to the eligible
  savings account by **31 May 2026.**
- **Hold requirement:** keep the deposit in place beyond **31 August
  2026.**
- **Cashback payment:** by **30 September 2026.**

**Caveats noted on the source banners.** Eligibility criteria apply.
The cashback amount and headline figure are taken from the live banner —
specific tier conditions (£500 / £1,200 etc.) should be checked
against the live Lloyds switch-and-save page at the time of any
customer query.

**Source files.** Promotion banner appears on `pages/savings.md`,
`pages/savings__fixed-rate.md`, and several other hub pages.

---

## Appendix A. Source file index

This knowledge base was assembled from the following 40 scraped pages
(all stored in `pages/` alongside `combined.md`):

| Page file | Mapped sections in this KB |
| --- | --- |
| `savings.md` | §2, §4.1, §12.1 |
| `savings__easy-saver.md` | §3.1 |
| `savings__standard-saver.md` | §3.2 |
| `savings__club-lloyds-saver.md` | §3.3 |
| `savings__club-lloyds-advantage-saver.md` | §3.4 |
| `savings__club-lloyds-monthly-saver.md` | §3.5 |
| `savings__monthly-saver.md` | §3.6 |
| `savings__child-saver.md` | §3.7 |
| `savings__online-fixed-bonds.md` | §3.8 |
| `savings__lend-a-hand.md` | §3.9 |
| `savings__instant-access.md` | §4.2 |
| `savings__fixed-rate.md` | §4.3, §12.1 |
| `savings__childrens.md` | §4.4 |
| `savings__club-lloyds.md` | §4.5 |
| `savings__joint-savings-account.md` | §4.6 |
| `savings__help-and-guidance__aer-explained.md` | §5.1 |
| `savings__help-and-guidance__base-rate.md` | §5.5 |
| `savings__help-and-guidance__what-does-per-annum-mean.md` | §5.6 |
| `savings__help-and-guidance__what-is-a-lump-sum.md` | §5.7 |
| `savings__help-and-guidance__isas-explained.md` | §6.1 |
| `savings__help-and-guidance__isa-allowance.md` | §6.2 |
| `savings__help-and-guidance__isa-top-up.md` | §6.3 |
| `savings__help-and-guidance__personal-savings-allowance.md` | §6.4 |
| `savings__help-and-guidance__tax-on-interest.md` | §6.5 (duplicate of §6.4) |
| `savings__help-and-guidance__save-or-invest.md` | §6.6 |
| `savings__help-and-guidance__how-safe-are-my-savings.md` | §7.1 |
| `savings__help-and-guidance__non-ukresidents.md` | §7.2 |
| `savings__help-and-guidance.md` | §8.1 (hub) |
| `savings__help-and-guidance__plan-your-savings.md` | §8.1 (duplicate hub) |
| `savings__help-and-guidance__understanding-savings.md` | §8.1 (duplicate hub) |
| `savings__help-and-guidance__savings-tips.md` | §8.2 |
| `savings__help-and-guidance__close-a-savings-account.md` | §9.1 |
| `savings__help-and-guidance__fixed-rate-maturity.md` | §9.2 |
| `savings__help-and-guidance__variable-rate-renewal.md` | §9.3 |
| `savings__save-the-change.md` | §10.1 |
| `savings__savings-calculator.md` | §10.2 |
| `savings__savings-calculator__calculator-total.md` | §10.2 |
| `savings__savings-calculator__emergency-rainy-day-fund.md` | §10.2 |
| `savings__existing-customer-information.md` | §11.1 (duplicate hub) |
| `savings__existing-customer-information__base-rate.md` | §11.2 |

## Appendix B. Known duplications in the source

Four URLs on the Lloyds site serve the **same "Savings support" hub
page**: `help-and-guidance.md`, `plan-your-savings.md`,
`understanding-savings.md`, and `existing-customer-information.md`. They
are consolidated in §8.1 and §11.1.

Two URLs serve the **same "Tax and your Personal Savings Allowance"
article**: `personal-savings-allowance.md` and `tax-on-interest.md`.
They are consolidated in §6.4.

The **FSCS protection blurb** ("eligible deposits up to £120,000") is
repeated on every product page in the source. It is captured once,
canonically, in §7.1, and referenced from every product section in §3.

The **AER and gross-rate definitions** also appear in an "Additional
information" expandable on every product page. They are captured once
in §5.1 and §5.2.

The **switch-and-save cashback banner** is reproduced on multiple hub
pages. It is captured once in §12.1.

## Appendix C. Coverage gaps

Items referenced on the Lloyds site that are **not** fully in this
knowledge base, because their own dedicated pages were not part of the
source scrape:

- **Cash ISA Saver, Club Lloyds Advantage ISA Saver, 1 Year Fixed Rate
  Cash ISA, 2 Year Fixed Rate Cash ISA, Instant Cash ISA, Junior Cash
  ISA, Smart Start** — appear here via comparison-table rows and
  cross-reference (§3.10, §4.1–§4.5) but lack standalone product
  pages. To match the detail level of §3.1–§3.9, those individual
  pages would need to be scraped.
- **Per-account rate-change tables** (old rate → new rate by product)
  following the December 2025 base-rate cut — these live on Lloyds'
  savings rates and charges PDFs at
  `/help-guidance/legal-information/rates-and-charges/savings.html`,
  which were not in the scrape.
- **Help to Buy ISA product detail** — referenced in §6.2 and §6.3 but
  not separately documented; scheme is closed to new applicants.
- **Investment products** (share dealing, Ready-Made Investments,
  Investment ISA) — referenced in §6.6 but explicitly out of scope.
- **Guide to inflation** — referenced from the Savings support hub but
  not scraped.

## Appendix D. Document metadata

- **Document title:** Lloyds Bank Personal Savings — Knowledge Base
- **Source:** `www.lloydsbank.com` personal savings section
- **Scrape window:** early–mid May 2026
- **Knowledge-base build date:** 12 May 2026
- **Source corpus:** 40 scraped pages, ~30,000 lines, ~116,000 words
  raw; ~50% chrome stripped.
- **Intended use:** retrieval source for a RAG chatbot answering UK
  personal-savings questions about Lloyds Bank products and policy.
- **Refresh trigger:** re-scrape when Lloyds publishes a Bank of England
  base-rate-driven rate change, when the cashback promotion in §12
  expires (30 September 2026), or at the start of a new UK tax year
  (April).
