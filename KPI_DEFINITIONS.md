# Reading the measures

Stock is valued at fixed unit standard cost in INR. Opening plus accepted receipts, returns and signed transfers less issues equals closing. Transfers pair identical SKUs at adjacent sites. Demand above available units sets the shortage flag. Usage is issue cost. Annualized turnover divides cumulative issues scaled by 12/months by the mean closing balance. DIO is 365/turnover. Coverage is 30 times closing divided by mean monthly demand. Undefined ratios stay blank.

Age measures days since last issue. Dead starts at the configured threshold, idle at 60 days and slow below 45 issues in the month. ABC uses running issue value ranked within each month with 80% and 95% cumulative cutoffs. XYZ uses demand standard deviation divided by its mean with boundaries 0.25 and 0.50. Zero demand falls into Z.

Safety stock rounds up z times monthly sigma times the square root of lead days/30. Reorder point adds expected lead demand. EOQ rounds up the square root of twice annual demand times ordering cost divided by annual unit holding cost. Reorder shows EOQ at or below the trigger. Excess is stock above reorder point plus one EOQ. Utilization divides closing units by slot capacity. Ratios on cards average individual rows.

Delivery score awards 70 points for arrival within 12 days plus 30 times accepted share. PPV is accepted quantity times price less standard rate. Production achievement is actual/planned. Yield is actual/material. Waste is input less output against a one-to-one standard. Cost includes material at standard and INR 12 conversion per good unit.

ABC ties use product and warehouse order. For stock cards, select the closing month before filtering to reorder rows. Stock is non-additive over time. Do not aggregate balances across snapshots.
