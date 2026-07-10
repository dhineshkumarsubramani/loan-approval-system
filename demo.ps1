# Loan Approval System Demo Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "LOAN APPROVAL SYSTEM - PROMPT ENGINEERING DEMO" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/3] MINIMAL PROMPT VERSION (5 words, 11 lines)" -ForegroundColor Yellow
Write-Host "------------------------------------------------" -ForegroundColor Yellow
Set-Location minimal-prompt
python loan_approval.py
Write-Host ""
Read-Host "Press Enter to continue"
Set-Location ..

Write-Host ""
Write-Host "[2/3] DETAILED PROMPT VERSION (80 words, 125 lines)" -ForegroundColor Yellow
Write-Host "---------------------------------------------------" -ForegroundColor Yellow
Set-Location detailed-prompt
python loan_approval.py
Write-Host ""
Read-Host "Press Enter to continue"
Set-Location ..

Write-Host ""
Write-Host "[3/3] CONTEXTUAL PROMPT VERSION (200 words + context, 389 lines)" -ForegroundColor Yellow
Write-Host "----------------------------------------------------------------" -ForegroundColor Yellow
Set-Location contextual-prompt
python loan_approval.py
Write-Host ""
Set-Location ..

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "DEMO COMPLETE" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Comparison Summary:" -ForegroundColor White
Write-Host "- Minimal:   5 words prompt  -> 11 lines code" -ForegroundColor White
Write-Host "- Detailed:  80 words prompt -> 125 lines code" -ForegroundColor White
Write-Host "- Contextual: 200 words + context -> 389 lines code" -ForegroundColor White
Write-Host ""
Write-Host "View detailed analysis in: docs\prompt_comparison.md" -ForegroundColor Cyan