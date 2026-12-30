sed -i '8110,8160s/name:defense-minister-kim/name:kim-song-un/' lists/cal/196601b.yaml
sed -i '/^defense-minister-kim:/d' sources/people.yaml
sed -i '/^  defense-minister-kim:/d' sources/polities.yaml
