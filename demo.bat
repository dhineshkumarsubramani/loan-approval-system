@echo off
echo ========================================
echo LOAN APPROVAL SYSTEM - PROMPT ENGINEERING DEMO
echo ========================================
echo.

echo [1/3] MINIMAL PROMPT VERSION (5 words, 11 lines)
echo ------------------------------------------------
cd minimal-prompt
python loan_approval.py
echo.
echo Press any key to continue...
pause >nul
cd ..

echo.
echo [2/3] DETAILED PROMPT VERSION (80 words, 125 lines)
echo ---------------------------------------------------
cd detailed-prompt
python loan_approval.py
echo.
echo Press any key to continue...
pause >nul
cd ..

echo.
echo [3/3] CONTEXTUAL PROMPT VERSION (200 words + context, 389 lines)
echo ----------------------------------------------------------------
cd contextual-prompt
python loan_approval.py
echo.
cd ..

echo.
echo ========================================
echo DEMO COMPLETE
echo ========================================
echo.
echo Comparison Summary:
echo - Minimal:   5 words prompt  -> 11 lines code
echo - Detailed:  80 words prompt -> 125 lines code  
echo - Contextual: 200 words + context -> 389 lines code
echo.
echo View detailed analysis in: docs\prompt_comparison.md
echo.
pause