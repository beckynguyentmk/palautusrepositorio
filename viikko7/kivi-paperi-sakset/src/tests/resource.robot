*** Settings ***
Library  Browser

*** Variables ***
${SERVER}       127.0.0.1:8000
${HOME_URL}     http://${SERVER}
${BROWSER}      chromium
${HEADLESS}     true
${CHROME_PATH}  ${EMPTY}

*** Keywords ***
Open And Configure Browser
    IF  $HEADLESS == 'true'
        New Browser  browser=${BROWSER}  headless=True  executablePath=${CHROME_PATH}
    ELSE
        New Browser  browser=${BROWSER}  headless=False
    END
    New Context
    New Page  about:blank

Go To Starting Page
    Go To  ${HOME_URL}
