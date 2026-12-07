# SavaTech Kenya - Junior Dev Checklist
# Read this BEFORE you type any fix. 5 steps, always in order.

## My Apps - DO NOT MIX
| App | Folder | File | 【entity-GitHub¦canonical_name=GitHub】 Repo | Live Site |
| SavaTech Kenya | ~/savatech-kenya | app.py | cmtclue/savatechke | savatech-kenya.onrender.com |
| Micro Savings | ~/render-app | app_render.py | cmtclue/micro-savings | micro-savings.onrender.com |

## BEFORE EVERY FIX
1. CHECK FOLDER:
   pwd
   # Must show the folder for the app you want to fix. If wrong, cd first.

2. CHECK STATUS + PULL:
   git status
   git pull origin main

3. ONE FIX, ONE FILE:
   # Name fix like: fix_ourwork.py, fix_hide.py, fix_footer.py
   # Only change ONE thing at a time.

4. TEST BEFORE PUSH:
   python -m py_compile app.py
   # Must say NO ERRORS. If error, DO NOT push.
   # For big changes, also run: python app.py and open http://localhost:5002

5. SMALL COMMIT + PUSH + VERIFY:
   git add app.py
   git commit -m "Fix ... - what you did"
   git push origin main
   # Wait 1-2 mins, open live site, check it works.
   # Then add 2 lines to my-log.txt

## SECRETS - NEVER IN CHAT / CODE / SCREENSHOT
- NEVER: 【entity-GitHub¦canonical_name=GitHub】 token ghp_..., DARAJA_CONSUMER_SECRET, DARAJA_PASSKEY, PINs, passwords
- 【entity-GitHub¦canonical_name=GitHub】 token -> ONLY in Termux Password prompt, saved by credential.helper store
- Daraja keys -> ONLY in Render > Environment
- If leaked by mistake: revoke in 【entity-GitHub¦canonical_name=GitHub】 / Daraja, make new one, never reuse old.

## WHEN STUCK
1. Copy LAST 5 lines of error
2. Check pwd - right folder?
3. Check python -m py_compile - syntax broken?
4. Check Render Logs - did it redeploy?
5. Ask with: folder + what I tried + error lines

## DONE LIST - 7 Dec 2026
- Hide-balance eye button on Micro Savings - DONE
- STK showing, balance updating - DONE
- Privacy / Terms on both sites - DONE
- Our Work - 3 projects on both sites - DONE
- 【entity-GitHub¦canonical_name=GitHub】 login saved with credential.helper store - DONE
