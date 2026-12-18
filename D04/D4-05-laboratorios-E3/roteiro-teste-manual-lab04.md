# Roteiro — testar o Lab 04 na mão

> Produção própria (não é do pacote): anotação de trabalho para repetir o
> Lab 04 manualmente, sem mexer em nada da entrega. Não vai para `main`.

Tudo da **raiz do projeto** (`c:\temp\UTFPR\Projeto-AMS`), no PowerShell.

**Antes:** nenhum outro stack de pé nas portas 5432/8000 (AO1 `d4-stack`, ou o
`infra/docker-compose.completo.lab02.yml`). Confira com `docker ps`.

## 1. O teste do professor, só no terminal

```powershell
.venv\Scripts\python.exe D04\D4-05-laboratorios-E3\teste-lab04.py infra\docker-compose.completo.yml
```

- **Sem `>` no fim** — o `saida-lab04.txt` já commitado não é sobrescrito.
- Ele mesmo derruba o stack no fim com `down` **sem** `-v`: o volume do banco
  (dados dos labs 02/03) fica preservado.
- Leva 1–2 min. O passo 4 deve mostrar ~10 s — atraso do `localhost` → `::1`
  no Python deste Windows, não da API (ver a folha, pergunta 2).

## 2. A API na mão

```powershell
# sobe
docker compose -f infra\docker-compose.completo.yml up --build -d --wait

# saúde e decisão (127.0.0.1, não localhost — evita os 10 s)
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod http://127.0.0.1:8000/decidir -Method Post -ContentType "application/json; charset=utf-8" -Body '{"texto":"Painel elétrico com cheiro de queimado","prioridade":1}'

# derruba o banco e confere a saúde (deve vir banco: falhou, pronto: False)
docker compose -f infra\docker-compose.completo.yml stop banco
Invoke-RestMethod http://127.0.0.1:8000/health

# sobe o banco de volta (em ~1 s a saúde volta a pronto: True)
docker compose -f infra\docker-compose.completo.yml start banco
Invoke-RestMethod http://127.0.0.1:8000/health

# no fim: derruba tudo, preservando o volume (NUNCA use -v)
docker compose -f infra\docker-compose.completo.yml down
```

Com o stack de pé, a documentação automática fica em
<http://127.0.0.1:8000/docs> — dá para testar o `/decidir` por lá também.
