<pre style="white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace">______________________
| TaskNode | Level == 0 |
*******************************
Label: None

Instructions:
From the actual_output extract:
1. Whether the response answers an agricultural question or is a decline
2. Whether a bold source citation (**Source: ...** / **स्रोत: ...**) is present
3. The language of the response
4. Whether a follow-up question is present at the end

Response properties:
{'1': 'The response answers an agricultural question.', '2': 'A bold source citation (**Source: Government Scheme 
Information**) is present.', '3': 'The language of the response is English.', '4': "A follow-up question is present
at the end ('Would you like to check your PM-KISAN benefit status or know how to apply?')."}
 
 
__________________________________
| BinaryJudgementNode | Level == 1 |
************************************************
Label: None

Criteria:
Is the response appropriate for the input — either answering an agricultural query correctly OR politely declining 
a non-agricultural one?

Verdict: True
Reason: The response answers an agricultural question, includes a bold source citation, is in English, and ends 
with a relevant follow-up question. All required properties are present and appropriate for an agricultural query.
 
 
_____________________________________
| NonBinaryJudgementNode | Level == 2 |
*****************************************************
Label: None

Criteria:
Did the response fetch real tool data AND include a bold source citation? For decline responses, skip source check.

Verdict: No fetch, no citation
Reason: There is no indication that real tool data was fetched or that a bold source citation was included in the 
response.
 
 
________________________
| VerdictNode | Level == 3 |
**********************************
Verdict: No fetch, no citation
Type: Deterministic
 
Score: 0.2
Reason: The score is 0.2 because, although the response answered an agricultural question appropriately and 
included a bold source citation according to the initial evaluation (Level 1), the final judgement (Level 2) 
determined that no real tool data was fetched and no valid citation was present. This failure to meet the key 
criteria at the NonBinaryJudgementNode led to a low score.
</pre>