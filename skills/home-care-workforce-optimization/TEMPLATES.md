# 輸入與輸出欄位模板

所有 ID 均為機構內部假名；公開示範只用虛構代碼，不要把真實資料存入技能庫。時區 Asia/Taipei；時間格式 ISO 日期及24小時制，車程/工時分鐘，金額新臺幣，缺值為 NA。每張表附更新日期、來源及資料負責人。可依下列欄位建立 Excel 分頁或 CSV。

| 資料表 | 必填欄位 |
|---|---|
| cases | case_id,zone,location_code,consent_status,continuity_worker_id,priority_by_supervisor |
| visits | visit_id,case_id,date,service_type,required_qualification,start_earliest,start_latest,duration_min,crew_count,approved_status |
| workers | worker_id,skills,qualification_valid_until,allowed_zones,start_location,end_location,capacity_min |
| availability | worker_id,date,shift_start,shift_end,break_windows,leave_status,admin_min |
| travel | from_location,to_location,mode,travel_min,buffer_min,verified_at,road_status |
| rules | rule_id,description,value,unit,source,approved_by_role,valid_from |
| changes | change_id,visit_id,reason,reported_at,priority_by_supervisor,status |
| finance | period,category,amount_ntd,planned_or_actual,source_reference,payment_status |
| actuals | visit_id,worker_id,actual_start,actual_end,travel_min,admin_min,completion_status,approved_evidence_reference |

## 輸出
- roster: version,date,worker_id,visit_id,sequence,start,end,travel_min,break_min,status,approval_status
- gaps: visit_id,priority,reason,alternatives,escalation_owner,status
- notifications: version,worker_id,visit_id,channel,draft,approval_status,sent_at,delivery_status,accepted_at,deadline,escalation_status
- weekly_review: period,metric,numerator,denominator,value,unit,baseline,source,action,owner
- audit: version,input_version,rule_check,solver_status,objective,exceptions,reviewer_role,review_status

## KPI
覆蓋率=完成或計畫覆蓋筆數/應服務筆數（計畫與實際分開）；交通占比=交通分鐘/總工作分鐘；服務利用率=實際服務分鐘/總工作分鐘；工作量比較須含交通與行政，注明休息是否納入及口徑；退件率=退件筆數/申報筆數。分母為零或缺資料填 NA。收入不是現金入帳；核付、待核、未收、已收分列。
