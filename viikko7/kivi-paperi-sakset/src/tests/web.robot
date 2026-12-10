*** Settings ***
Resource        resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Go To Starting Page

*** Test Cases ***
Human Against Human Round
    Click  css=[data-pelityyppi="a"]
    Get Text  id=pelimuoto  ==  Ihminen vastaan ihminen
    Click  css=[data-siirto="k"]
    Get Text  id=tila  ==  Ensimmäisen pelaajan siirto tallennettu. Pelaaja 2, tee siirtosi.
    Click  css=[data-siirto="s"]
    Get Text  id=piste1  ==  1
    Get Text  id=viimeisin  *=  Kivi
    Get Text  id=viimeisin  *=  Sakset

Human Against Simple AI Round
    Click  css=[data-pelityyppi="b"]
    Get Text  id=pelimuoto  ==  Ihminen vastaan yksinkertainen tekoäly
    Click  css=[data-siirto="k"]
    Get Text  id=viimeisin  *=  Edellinen kierros

Human Against Improved AI Round
    Click  css=[data-pelityyppi="c"]
    Get Text  id=pelimuoto  ==  Ihminen vastaan parannettu tekoäly
    Click  css=[data-siirto="p"]
    Get Text  id=viimeisin  *=  Edellinen kierros

Match Ends When Player One Reaches Five Wins
    Click  css=[data-pelityyppi="a"]
    FOR  ${index}  IN RANGE  5
        Click  css=[data-siirto="k"]
        Click  css=[data-siirto="s"]
    END
    Get Text  id=piste1  ==  5
    Get Text  id=tila  ==  Pelaaja 1 voitti ottelun!
    Get Element States  css=[data-siirto="k"]  contains  disabled

New Game Returns To Selection
    Click  css=[data-pelityyppi="b"]
    Click  css=[data-siirto="k"]
    Click  id=uusi-peli
    Get Element States  id=valikko  contains  visible
    Get Element States  id=peli  contains  hidden
