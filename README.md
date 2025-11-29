
# Printer Interface
Sistema em Python para automação do processo de impressão de etiquetas industriais, gravação de dados em máquinas laser e validação de dispositivos junto ao servidor para expedição.
Ideal para ambientes fabris que exigem rastreabilidade, integração e controle eficiente das etapas de produção e expedição.

## Funcionalidades
- Impressão de etiquetas de ultrassom
- Gravação de dados em máquinas laser
- Validação e expedição de dispositivos via servidor

## Protocolo de Comunicação Laser

O sistema utiliza um protocolo JSON para comunicação entre a interface e a máquina laser:

```json
{"cmd": "PART_NUMBER", "step": "STEP", "await": FLAG}
```

- **PART_NUMBER**: Part Number do dispositivo (comparado com o selecionado na interface)
- **STEP**: Informação a ser gravada (`device_id`, `qrcode`, `barcode`, `sta_mac`, `eth_mac`)
- **FLAG**: Finaliza a seção. Se `false`, limpa o `device_id` da memória e aguarda novo comando; se `true`, utiliza o `device_id` salvo para validar o próximo parâmetro.

### Exemplos de Fluxo

#### Padrão
1. Laser → Interface: `{ "cmd": "GL-EMF11H04", "step": "device_id", "await": false } +`
2. Usuário insere: `device_id`
3. Interface → Laser: `device_id`

#### Neoenergia
**Fluxo principal:**
1. Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "device_id", "await": true } +`
2. Usuário insere: `device_id`
3. Interface → Laser: `device_id`
4. Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "qrcode", "await": true } +`
5. Interface → Laser: `qrcode`
6. Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "barcode", "await": false } +`
7. Interface → Laser: `barcode`
1. Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "device_id", "await": true } +`

**Fluxos específicos:**
- `device_id`: Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "device_id", "await": false } +` → Usuário insere → Interface → Laser
- `qrcode`: Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "qrcode", "await": false } +` → Usuário insere → Interface → Laser
- `barcode`: Laser → Interface: `{ "cmd": "GL-EMF11H04NEOENERGIA", "step": "barcode", "await": false } +` → Usuário insere → Interface → Laser

#### GLStation
**Fluxo principal:**
1. Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "device_id", "await": true } +`
2. Usuário insere: `device_id`
3. Interface → Laser: `device_id`
4. Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "sta_mac", "await": true } +`
5. Interface → Laser: `sta_mac`
6. Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "eth_mac", "await": false } +`
7. Interface → Laser: `eth_mac`
1. Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "device_id", "await": true } +`

**Fluxos específicos:**
- `device_id`: Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "device_id", "await": true } +` → Usuário insere → Interface → Laser
- `sta_mac`: Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "sta_mac", "await": true } +` → Usuário insere → Interface → Laser
- `eth_mac`: Laser → Interface: `{ "cmd": "GL-STF03H05", "step": "eth_mac", "await": false } +` → Usuário insere → Interface → Laser

## Como gerar o executável

- **Simples:**
	```powershell
	pyinstaller main.spec
	```
	Gera o executável sem proteção adicional.

- **Com ofuscação (PyArmor):**
	```powershell
	pyarmor gen --pack main.spec -r main.py app/ gl_serial_api/ gl_server_http_api/ GL_Factory_Interface_Design/ jig/ factory/
	```
	Ofusca todos os arquivos Python e gera o executável protegido.

> **Observação:** Certifique-se de que o PyArmor está licenciado e instalado corretamente para proteger todos os arquivos do projeto.


## Como gerar resources_rc

pyside6-rcc GL_Factory_Interface_Design\resources\resources.qrc -o resources_rc.py
