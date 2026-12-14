# Campbell, verifica secondaria con griglia fine
2026-12-12T09:01:59Z
La prova A rimane quella fissata in PROTOCOLLO.md. Dopo la corrispondenza osservata a Osiride e prima di disporre di r24 per Campbell, aggiungo una verifica separata G. Cambio solo il passo del primo stadio, da 0,01 a 0,0001 pixel nei 2 assi. Stessi 17 controlli, stessa regola di localizzazione e medesima lettura secondaria in profondità. Ogni esecuzione scrive i propri controlli prima della centrale. Riportare A e G anche se discordanti. Non adattare la linea in base al primo esito.

Dalla cartella principale dopo i comandi del protocollo, eseguire anche

```bash
source "$PWD/ambiente.sh"
esegui_python_sar "$PWD/campbell/prova_campbell.py" --fine
```
