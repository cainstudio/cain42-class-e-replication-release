# Researcher Disclosure (required for independence)

Any result submitted toward a Class E designation must be accompanied by a signed
disclosure. A result without a disclosure is treated as **unverified**, not as an
independent replication.

## 1. Required statements

Complete and sign all of the following (true statements only):

1. **Identity.** Name or persistent public identifier, and a contact or public key.
2. **Affiliation.** Employer(s), institution(s), and any funding source during the
   period of the work.
3. **Independence.** A statement of whether you are, or ever were, affiliated with
   FIRME AI CORPORATION, the CAIN-42 team, or anyone who developed or commissioned
   the study. If yes, the result cannot be counted as independent (Class E).
4. **Financial interest.** Any payment, equity, grant, or other financial
   relationship with FIRME AI CORPORATION or CAIN-42, and its amount/type if any.
5. **Organizational relationship.** Any employment, consultancy, shared
   membership, or material collaboration with the CAIN-42 team or its owners.
6. **Hardware/environment.** Confirmation the run happened on your own hardware or
   infrastructure, not CAIN-controlled machines or credentials.
7. **Commission status.** Confirmation you were not selected, commissioned, or
   directed to do this work by FIRME AI CORPORATION or CAIN-42.

## 2. Conflict of interest

If any relationship exists, state it plainly. A disclosed relationship does not
automatically disqualify a result, but it changes the classification (for example,
to a commissioned or internal check rather than an independent replication).

## 3. Signature

Sign the disclosure together with your attestation (Ed25519/PGP/minisign). The
`ATTESTATION_TEMPLATE.json` has `affiliation` and `independence_statement` fields;
attach this fuller disclosure alongside it.

## 4. What CAIN-42 commits to

- Not to select, commission, or pay any researcher toward Class E.
- Not to claim independence for any result whose disclosure is missing or false.
- To publish the negative/favorable result either way, with the disclosure.
