# BIOSagent

Status = InitializeDevice();


Agent 不應該只看這一行，而應該進一步分析：
1. 目前 C File 的 Include。
2. InitializeDevice 是否存在於其他 C File。
3. 是否存在對應的 .h。
4. 是否受 #ifdef 控制。
5. 是否屬於其他 Module。
6. DSC、INF 中是否有相關 Library Class 或模組依賴設定。


發生 C4013 時，Agent 應該分析整個相關範圍，而不是只分析錯誤行。

我建議採用以下搜尋順序：
1. 搜尋 Function Declaration
   
   搜尋專案內是否有 InitializeDevice 的函式宣告。
2. 搜尋 Function Definition
   
   確認函式是否真的存在於其他 C File。
3. 搜尋 Header Include
   
   確認對應 Header 是否被正確 Include。
4. 檢查 Conditional Compilation
   
   分析 #ifdef、#if 是否導致宣告被排除。
5. 檢查 AMI Module Dependency
   
   視情況檢查 INF、DSC、Library Class 等依賴關係。
這裡我建議先用 Python 做靜態搜尋，再讓 LLM 解讀結果。




Skill 1 — Compiler Log Analyzer

讀取 build log、擷取 Error Code、檔案路徑、行號、錯誤訊息。

Skill 2 — Error Knowledge Retriever

依據 Cxxxx / Dxxxx 查詢 Microsoft 文件、AMI 專案知識庫及歷史修復紀錄。

Skill 3 — BIOS Context Analyzer

讀取錯誤位置附近的程式碼、Header、Include、Macro、Function Declaration 及相關模組。

Skill 4 — Code Repair Agent

分析根本原因、產生修正 Diff，並說明修正依據。

Skill 5 — Build Verification Agent

經過人工核准後重新編譯，確認原始錯誤是否消失，以及是否引入新錯誤。
