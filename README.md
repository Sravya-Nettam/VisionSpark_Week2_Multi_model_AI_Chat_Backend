# Multi-Model AI Chat Backend



## Project Overview



This project is developed as part of the Vision Spark Week 2 internship assignment.



It is a Python-based command-line chat application that supports multiple AI providers, including OpenAI and Google Gemini.



## Features



- OpenAI and Gemini provider selection.

- API key configuration using environment variables.

- Missing credential validation.

- Unknown provider rejection.

- Empty response and exception handling.

- Independent conversation histories.

- Asynchronous text streaming.

- Interrupted stream handling.

- Automated testing using pytest.



## Technologies Used



- Python 3.11

- OpenAI SDK

- Google GenAI SDK

- python-dotenv

- pytest



## System Architecture



### Architecture Diagram



    +----------------------+

    |     Client (CLI)     |

    |  User enters message |

    +----------+-----------+

               |

               v

    +----------------------+

    | Application Server   |

    | Python Chat Backend  |

    |                      |

    | - Provider Selection |

    | - API Configuration  |

    | - Chat Management    |

    | - API Key Storage    |

    +----------+-----------+

               |

               v

    +----------------------+

    |   Provider Boundary  |

    |                      |

    |  +----------------+  |

    |  |   OpenAI API   |  |

    |  +----------------+  |

    |  |   Gemini API   |  |

    |  +----------------+  |

    +----------------------+



### API Key Security



- API keys are stored in the backend `.env` file.

- The client never receives API keys.

- The backend authenticates requests with the selected provider.

- The `.env` file is excluded from GitHub using `.gitignore`.



## Installation and Execution



1. Clone the repository.

2. Create a virtual environment:



   `python -m venv .venv`



3. Activate it:



   `.venv\Scripts\activate`



4. Install dependencies:



   `pip install -r requirements.txt`



5. Create a `.env` file using `.env.example` as a template.

6. Add your API keys to `.env`.

7. Run the application:



   `python main.py`



## Run Tests



Execute:



`python -m pytest -v`



## Evaluation Results

| Test Category | Result |
|---|---|
| Valid chat message | Passed |
| Empty chat message | Passed |
| Empty provider response | Passed |
| Exception handling | Passed |
| Conversation isolation | Passed |
| Valid response fixture | Passed |
| Empty response fixture | Passed |
| Exception fixture | Passed |
| Unknown provider rejection | Passed |
| Missing OpenAI API key | Passed |
| Missing Gemini API key | Passed |
| Normal streaming | Passed |
| Interrupted streaming | Passed |

**Total tests: 13 passed, 0 failed.**



## Project Status



Core implementation and automated tests completed.

The OpenAI and Gemini provider integrations are implemented in code, but live API calls have not yet been verified.

Streaming is demonstrated using a simulated asynchronous generator.

Fixture demonstrations use predefined JSON files.

