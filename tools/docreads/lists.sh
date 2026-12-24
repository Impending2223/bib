S=${READS:?the working folder}; H=/home/user/bib/tools/docreads; cd /home/user/bib
while read s v i; do python3 tools/survey/document_lists.py $s $v $S/txt/$i.txt --out notes/$s-reading/$v.tsv --runs 120; done <<X
aapd 1961 1J21gJO6J-__PuOcokwW9Qyk3FYNdRC9D
aapd 1962 1hul5LJOy80nIV6PgczN0IRNiLfbewLqI
aapd 1963 1yVsSNt6O7vzIMa--gFVhXooce-hHA6d4
aapd 1964 18PfSOwfTxh67kRBkf9MTRGsT6Yu7t53t
aapd 1965 1QcZTWLqnXTPYOR0NspYztVX7htf9-a-n
aapd 1966 1kexywdMTK_OQB5Hv6CRpaLVvabyP07lH
aapd 1967 1Uq5gQD1NK8kEL_T6t3symc-vy8jD4oTg
aapd 1968 1dqOThYmeuyokvwVWYYUs39Tpwcrat5PT
ddf 1960-1 1p5I428VSzEwsmc_Kv7OIMO2u14YSen2e
ddf 1960-2 1JpPuz6RZr2yiGpVQnsbd9O16A98jLT3D
ddf 1961-1 13Lz-sUa_dxkX_0_g54NmlI8VMSb6c0Se
ddf 1961-2 1o_T9rThAjwcsiZoiFHRCVApj0oD0Ugay
ddf 1962-1 1XcAzeGSc443lT3JXZvbmE-NG7nOQ-mk1
ddf 1962-2 1bRYx5tiGLauTm_05kBLZnaaGjoJIDl24
ddf 1963-1 1ACV_MHg_84xQCWvjF8kCh0wyULTuhJK0
ddf 1963-2 1OO1ldMgTHKi0nskC6H5-2ycuAxtjAsyx
ddf 1964-1 1m_fBzARft9SMCnZo7gBolF-Irhd3jmnD
ddf 1964-2 1M8FraPDvqXNk1n5dlSRS8mkhwAlOaK54
ddf 1965-1 1fMPeYu9cSy-ZN-QeoyNKAvUfn220zHUM
ddf 1965-2 1mDciIL3Fg_k1JmRxqvz6ktB5dOrxq5AI
X
