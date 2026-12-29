# Coiman Roads (CMR)

**Estado do projeto: fase de conceito. Ainda não existe qualquer serviço de produção.**

O Coiman Roads é um projeto proposto de infraestruturas, mobilidade e informação territorial multimodal no ecossistema Coiman. As estradas continuam a ser uma área central, em conjunto com caminhos de ferro, transportes públicos, aviação, ligações marítimas e fluviais, mobilidade pedonal e ciclável, micromobilidade, logística, estacionamento e acessibilidade. O CMR abrange também o contexto dos lugares e da vida quotidiana, incluindo serviços públicos, uso do solo, edifícios, serviços de utilidade pública a um nível adequado, ambiente, riscos naturais, atividade económica, turismo, habitação, espaços públicos e planeamento. A visão a longo prazo consiste em reunir uma enciclopédia de infraestruturas e lugares, cartografia detalhada e planeamento de viagens multimodais através de uma base de dados comum, rastreável e atualizada no tempo.

Este repositório público documenta o conceito e os planos em evolução. Não representa um produto concluído, um mapa em funcionamento ou um serviço de navegação. Não existem datas de lançamento prometidas.

## Áreas do projeto
- **CMR Wiki** — enciclopédia de infraestruturas de transporte, lugares, operadores e serviços de mobilidade.
- **CMR Maps** — representação geográfica detalhada de redes rodoviárias, ferroviárias, transportes públicos, aviação, infraestruturas marítimas, percursos pedonais, ciclovias e infraestruturas associadas.
- **CMR Navigation** — planeamento de viagens multimodais e navegação terrestre, com base em dados de redes, serviços e operações devidamente verificados.
- **CMR What If?** — área separada para infraestruturas propostas, canceladas, adiadas, modificadas ou nunca construídas.
- **CMR Those Old Times** — enciclopédia histórica e mapa temporal para explorar a evolução das estradas, caminhos de ferro, portos, aeroportos, aeródromos, ligações marítimas e transportes públicos ao longo dos séculos.

## CMR Those Old Times
Explora a história dos transportes e das infraestruturas desde os percursos pré-históricos e a Hispânia romana, passando por Al-Andalus, o Reino de Portugal e os territórios ultramarinos, a República, a ditadura, a Revolução dos Cravos, a Expo 98 e a atualidade. Abrange estradas, caminhos de ferro, portos, aeroportos, aeródromos, ligações marítimas, transportes públicos e os lugares que estes ligavam. Inclui artigos históricos, estados datados das redes, um mapa com linha temporal arrastável, seleção manual de datas e acontecimentos relevantes.

## Lugares, serviços e contexto territorial
O CMR Wiki documentará as regiões, municípios, freguesias, cidades, vilas, aldeias e outras localidades de Portugal, incluindo mapas, limites administrativos, população, área, história e infraestruturas relevantes. Abrangerá redes rodoviárias e ferroviárias, transportes públicos, aeroportos, aeródromos, heliportos, portos, terminais fluviais, operadores, serviços, estações, paragens e interfaces. Relacionará também os lugares com serviços de saúde, educação, apoio social e administração pública, edifícios e entradas públicas, serviços de utilidade pública a um nível seguro, ambiente, riscos naturais, uso do solo, emprego, indústria, agricultura, turismo, cultura, lazer, habitação e projetos de planeamento. As infraestruturas encerradas, abandonadas ou substituídas serão preservadas como registos históricos.

Os dados de transportes públicos devem distinguir horários publicados, previsões em tempo real, circulação observada e avisos de serviço. As fontes oficiais dos operadores têm prioridade e devem apresentar a origem e a hora da última atualização. Dados em tempo real desatualizados ou em falta nunca podem ser apresentados como prova de pontualidade.

## Inteligência de perturbações em tempo real
O CMR Navigation deverá acompanhar perturbações atuais e planeadas nas estradas, caminhos de ferro, transportes públicos, aviação de passageiros, ligações fluviais e acessos terrestres a aeroportos e portos, recorrendo a fontes oficiais autorizadas, dados dos operadores, notícias cuja utilização seja permitida e participações voluntárias dos utilizadores. A IA poderá cruzar informação, identificar percursos afetados e apresentar alternativas, mantendo os factos confirmados separados dos relatos por confirmar e das estimativas. Cada aviso deverá indicar a fonte, o grau de confiança e a hora da última atualização.

Os utilizadores poderão guardar percursos habituais e receber avisos sobre perturbações relevantes no dia anterior à viagem. Esta funcionalidade deverá estar desativada por defeito e exigir consentimento explícito. A deteção automática de percursos exige consentimento separado, avaliação de privacidade e controlos para consultar, suspender e eliminar os dados guardados. A localização contínua não estará ativa por defeito.

## Custos de viagem, veículos e alertas
O CMR Navigation deverá comparar o custo total das viagens, incluindo portagens, combustível, carregamento elétrico, tarifas de transportes públicos, voos, ferries, bagagem, taxas de reserva, estacionamento e custos de táxi/TVDE. Os perfis opcionais de veículos permitirão estimativas de consumo adaptadas ao modelo e à motorização. Será possível comparar automóvel, transportes públicos, avião, ferry, deslocações a pé, corrida, bicicleta e outros modos.

Um sistema configurável de alertas abrangerá limites de velocidade, controlo de velocidade média, perigos rodoviários, cortes, perturbações nos transportes públicos e participações dos utilizadores. Os perfis de condução aprendidos serão opcionais e exigirão consentimento explícito e avaliação de privacidade. Os avisos de velocidade devem promover o cumprimento contínuo dos limites legais e nunca ensinar a contornar a fiscalização.

## Âmbito geográfico inicial
A primeira versão planeada será dedicada exclusivamente a Portugal Continental, aos Açores e à Madeira, incluindo Porto Santo. Espanha será o próximo país previsto, após a primeira atualização de Portugal. A expansão para outros países exigirá investigação e aprovação próprias.

## Princípios fundamentais
- Todos os conceitos atualmente documentados estão aprovados pelo responsável do projeto ao nível do conceito e dos requisitos. Esta aprovação não autoriza implementação, integrações de produção, serviços pagos, recolha de dados em segundo plano ou lançamentos públicos.
- Os dados factuais devem ter fontes rastreáveis e informação sobre licenças.
- Não se devem inventar infraestruturas, serviços, geometrias, acessos, horários ou estados operacionais em falta.
- As infraestruturas hipotéticas devem estar separadas das infraestruturas operacionais.
- **Os dados do CMR What If? nunca podem ser utilizados na navegação ativa.**
- Acesso público não significa autorização de reutilização. É necessário verificar a licença e as condições de cada fonte.

## Direção tecnológica

A base tecnológica selecionada utiliza TypeScript com React para a aplicação Web, Node.js com NestJS para o servidor, Tauri 2 para a aplicação de computador, Kotlin com Jetpack Compose para Android, Swift com SwiftUI para iOS, Python para os processos geoespaciais, SQL com PostgreSQL/PostGIS para os dados canónicos e Rust para componentes cujo desempenho justifique essa escolha.

O CMR Maps será desenvolvido de forma independente com MapLibre GL JS na Web e no computador e MapLibre Native nos dispositivos móveis, sujeito a validação em cada plataforma. O CMR será responsável pelo seu modelo geográfico, topologia rodoviária, processos de dados, publicação de tiles, estilos e validação. O motor cartográfico do Flags Revamp não será portado e a conclusão desse projeto não é uma dependência do CMR. Poderão ser reutilizados conjuntos de dados geográficos originais do FR após verificar a origem, licença, precisão e adequação.

A [especificação de Arquitetura da Plataforma e Contratos API](docs/PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md) define a arquitetura, as responsabilidades e os limites de implementação.

## Documentação

Consulta o [índice completo da documentação](docs/README.md) para encontrar todas as especificações e respetivas áreas de responsabilidade.
### Fundação do projeto
- [Conceito do projeto](docs/PROJECT_CONCEPT.md)
- [Requisitos dos produtos](docs/PRODUCT_REQUIREMENTS.md)
- [Roteiro provisório](docs/ROADMAP.md)
- [Plano de cobertura de Portugal](docs/PORTUGAL_COVERAGE_PLAN.md)
- [Cobertura da aviação e inventário de aeródromos em Portugal](docs/AVIATION_COVERAGE_PLAN.md)

### Especificações dos produtos
- [CMR Maps](docs/MAP_SPECIFICATION.md)
- [Sinalização rodoviária](docs/ROAD_SIGNAGE_SPECIFICATION.md)
- [Estacionamento](docs/PARKING_SPECIFICATION.md)
- [CMR What If?](docs/WHAT_IF_SPECIFICATION.md)
- [CMR Those Old Times](docs/THOSE_OLD_TIMES_SPECIFICATION.md)
- [Lugares, localidades e transportes públicos](docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md)
- [Inteligência de perturbações em tempo real](docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md)
- [Integração do Flags Revamp](docs/FLAGS_INTEGRATION.md)

### Fundação da aplicação e qualidade
- [Motor de encaminhamento e viagens](docs/ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md)
- [Pesquisa, geocodificação e descoberta](docs/SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md)
- [Experiência de utilização e sistema de design](docs/APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md)
- [Ingestão e ciclo de vida dos dados](docs/DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md)
- [Funcionamento offline e resiliência](docs/OFFLINE_AND_RESILIENCE_SPECIFICATION.md)
- [Acessibilidade e design inclusivo](docs/ACCESSIBILITY_AND_INCLUSIVE_DESIGN_SPECIFICATION.md)
- [Segurança, privacidade e gestão de contas](docs/SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md)
- [Testes, aceitação e garantia da qualidade](docs/TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md)
- [Operações e fiabilidade dos serviços](docs/OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md)
- [Arquitetura da plataforma e contratos API](docs/PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md)
- [Gestão editorial e de conteúdos do Wiki](docs/WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md)
- [Contas, sincronização e personalização](docs/ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md)
- [Notificações e preferências do utilizador](docs/NOTIFICATIONS_AND_USER_PREFERENCES_SPECIFICATION.md)
- [Internacionalização e localização](docs/INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md)
- [Desempenho e gestão de recursos](docs/PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md)
- [Feedback e apoio ao utilizador](docs/USER_FEEDBACK_AND_SUPPORT_SPECIFICATION.md)
- [Critérios de aceitação do MVP e dos lançamentos](docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md)
- [Índice da documentação e registo de dependências](docs/DOCUMENTATION_INDEX_AND_DEPENDENCY_REGISTER.md)
- [Métricas de cobertura de Portugal](docs/PORTUGAL_COVERAGE_METRICS_SPECIFICATION.md)
- [Custos operacionais e sustentabilidade](docs/OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md)

### Investigação e contribuição
- [Investigação e fontes de dados](docs/RESEARCH_AND_DATA_SOURCES.md)
- [Normas de dados](docs/DATA_STANDARDS.md)
- [Fluxo de desenvolvimento supervisionado](docs/SUPERVISED_DEVELOPMENT_WORKFLOW.md)
- [Contribuir](CONTRIBUTING.md)
- [Instruções para Claude Code](CLAUDE.md)
- [README em inglês](README.md)

## Idiomas
A documentação pública deverá suportar inglês e português europeu. As especificações técnicas e instruções para assistentes de programação devem ser escritas em inglês.

## Licenciamento
Ainda não foi escolhida uma licença para o software ou para os dados. Até ser adicionada uma licença de forma explícita, não se deve assumir que os conteúdos podem ser reutilizados. Os conjuntos de dados de terceiros mantêm as respetivas licenças e condições.


## Navegação inteligente e semáforos
O CMR Navigation deverá funcionar em telemóveis, tablets e ecrãs de veículos compatíveis. Distinguirá semáforos comuns de sistemas confirmados que detetam a velocidade e podem provocar a passagem para vermelho, câmaras de fiscalização de passagem no vermelho, radares de velocidade e troços de controlo de velocidade média. Os limites de ativação e os tempos dos semáforos terão de ser sustentados por fontes fiáveis. As estimativas indicarão a sua incerteza e os avisos promoverão uma condução segura e dentro da lei.

As interfaces para Android Auto, Android Automotive OS e Apple CarPlay serão concebidas separadamente e dependerão dos requisitos técnicos e das aprovações de cada plataforma. Antes da distribuição nas lojas, poderão ser disponibilizados APK de teste através do repositório oficial do GitHub. Estão previstos uma aplicação com os cinco produtos, versões individuais e algumas combinações selecionadas. Nas lojas públicas será privilegiada uma única aplicação modular, para reduzir o risco associado a aplicações repetitivas. O iOS não utiliza APK.

O CMR Maps deverá poder ser integrado no CMR Wiki através do mesmo componente cartográfico e dos mesmos dados geográficos, sem manter uma segunda implementação independente.

Consultar a [especificação de navegação, inteligência de semáforos e distribuição](docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md).

## Aviação e viagens de avião

O âmbito previsto do CMR inclui aeroportos, aeródromos, campos de aviação regionais, heliportos, ligações aéreas de passageiros, informação dos terminais e acessos terrestres. Estes registos serão integrados no CMR Wiki, Maps, Navigation, What If? e Those Old Times. A informação de voos exige fontes autorizadas e atualizadas. O CMR não é um sistema de navegação aérea para pilotos nem presta aconselhamento de segurança de voo. Consulta a especificação de aviação e aeródromos em `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

O inventário de instalações de aviação em Portugal está em `docs/AVIATION_COVERAGE_PLAN.md`. A especificação geral encontra-se na secção 38 de `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

## Contexto territorial e serviços essenciais

A especificação transversal define a cobertura de uso do solo, edifícios, serviços essenciais, serviços de utilidade pública, ambiente, riscos, economia, turismo, habitação, espaços públicos e planeamento: [Contexto Territorial e Serviços Essenciais](docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md). O CMR limita-se à informação de interesse público e ao acesso aos lugares. Não publica dados pessoais nem detalhes sensíveis de infraestruturas críticas.

## Bem-estar em viagem e integração de saúde

O CMR prevê funcionalidades transversais de bem-estar em viagem, incluindo pausas, conforto dos passageiros, acessibilidade sensorial, gestão de áudio e continuidade da viagem. Prevê também uma capacidade separada para integrar dados e alertas de dispositivos médicos autorizados, com uma primeira avaliação centrada numa ponte de áudio de saúde e na monitorização da glicose.

O CMR não substitui os ecrãs principais dos dispositivos médicos, não diagnostica doenças, não recomenda tratamentos e não altera as definições dos dispositivos. As integrações dependem de autorização das fontes, compatibilidade das plataformas e avaliações de privacidade, segurança e regulamentação.

Consultar [Experiência de Bem-estar em Viagem](docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) e [Integração de Saúde e Dispositivos Médicos](docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md).
