1. Why did you choose to use an LLM for invoice data extraction? Couldn't you have implemented the extraction using traditional programming approaches instead? Given that LLM calls are expensive, how do you justify their use?

2. How did you ensure that information was extracted accurately from invoices having different formats, layouts, and structures? How did your extraction pipeline handle these variations?

3. You mentioned providing instructions or patterns to the LLM, such as how a Purchase Order (PO) number might appear in a document. If you already knew these patterns, why couldn't you hardcode them using rules or regular expressions? Why was an LLM still necessary?

4. When using OCR (Optical Character Recognition), were you extracting only specific fields from the invoice, such as invoice number, PO number, amount, and date, or were you extracting the entire document content first and then identifying the required fields?