# Findings from the seeded demonstration

[Independent control totals](controls.md)

Run the numbered statements in analytics.sql against output/analysis.db. Results show the leading group with ties broken by key. All inferences are hypotheses.

## 1. Which warehouse holds most stock value?

Grouping by warehouse and ranking sum(value) gives **3** at **23,388,121.0000**. High closing units could explain the pattern. Check capacity. The synthetic ranking cannot establish cause or commercial impact.

## 2. Which item ties up most capital?

Grouping by product and ranking sum(value) gives **1064** at **619,514.0000**. High standard cost could explain the pattern. Inspect batch sizes. The synthetic ranking cannot establish cause or commercial impact.

## 3. Which category has most shortages?

Grouping by category and ranking sum(short) gives **Finished** at **91.0000**. Variable consumption could explain the pattern. Revisit buffers. The synthetic ranking cannot establish cause or commercial impact.

## 4. Where is idle capital highest?

Grouping by warehouse and ranking sum(case when speed='Dead' then value else 0 end) gives **3** at **6,941,851.0000**. No recent issues could explain the pattern. Review for transfer. The synthetic ranking cannot establish cause or commercial impact.

## 5. Which category needs most replenishment?

Grouping by category and ranking sum(reorder) gives **Finished** at **27,387.0000**. Low cover could explain the pattern. Review purchase quantities. The synthetic ranking cannot establish cause or commercial impact.

## 6. Which supplier has the longest lead time?

Grouping by supplier and ranking avg(lead) gives **55** at **11.0000**. Delivery delays could explain the pattern. Review service agreements. The synthetic ranking cannot establish cause or commercial impact.

## 7. Which supplier accounts for most spend?

Grouping by supplier and ranking sum(spend) gives **17** at **10,731,526.0000**. Broad product range could explain the pattern. Consider alternate sources. The synthetic ranking cannot establish cause or commercial impact.

## 8. Which unit wastes most material?

Grouping by unit and ranking sum(waste) gives **1** at **30,995.0000**. High throughput could explain the pattern. Review yield. The synthetic ranking cannot establish cause or commercial impact.

## 9. Which unit has highest plan attainment?

Grouping by unit and ranking sum(actual)*1.0/sum(planned) gives **0** at **0.9275**. Fewer rejects could explain the pattern. Compare production scheduling. The synthetic ranking cannot establish cause or commercial impact.

## 10. Which category has greatest price variance in INR?

Grouping by category and ranking sum(ppv) gives **Consumable** at **1,349,426.0000**. Variable unit premiums could explain the pattern. Review negotiated rates. The synthetic ranking cannot establish cause or commercial impact.
