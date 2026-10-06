import sqlite3


def create_atlas_sql():
    try:
        connection = sqlite3.connect(":memory:")
        # connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")

        data_companies = [
            ("GOOGL", "ALPHABET INC"),
            ("NVDA", "NVIDIA"),
            ("MSFT", "MICROSOFT"),
            ("META", "META INC"),
        ]

        data_market_quotes = [
            (1, 349, 25000000),
            (1, 360, 25500000),
            (1, 355, 24000000),
            (2, 200, 15000000),
            (2, 199, 15500000),
            (2, 230, 14000000),
            (3, 400, 13500000),
            (3, 410, 12500000),
            (3, 420, 11000000),
        ]

        connection.execute(""" CREATE TABLE COMPANIES (ID INTEGER NOT NULL PRIMARY KEY,
                                                   SYMBOL varchar(20) NOT NULL UNIQUE,
                                                    NAME varchar(50) NOT NULL
                                                    )""")

        connection.execute(""" CREATE TABLE MARKET_QUOTES (ID INTEGER NOT NULL PRIMARY KEY,
                                                       COMPANY_ID INTEGER NOT NULL,
                                                       PRICE DECIMAL NOT NULL,
                                                        VOLUME BIGINT NOT NULL,
                                                        FOREIGN KEY (COMPANY_ID) REFERENCES COMPANIES(ID)
                                                        ON DELETE RESTRICT
                                                        )""")

        connection.executemany(
            """INSERT INTO COMPANIES(SYMBOL,NAME)
                                VALUES(?,?)""",
            data_companies,
        )

        connection.executemany(
            """INSERT INTO MARKET_QUOTES(COMPANY_ID,PRICE,VOLUME)
                                VALUES(?,?,?)""",
            data_market_quotes,
        )

        result = connection.execute("SELECT * FROM COMPANIES")
        company_select = result.fetchall()
        # print(company_select)

        """ 
        for row in result:
            print(f"COMPANY ID : {row['ID'] :<10} COMPANY SYMBOL : {row['SYMBOL'] :<40} COMPANY NAME : {row['NAME']:<60}" )
        """
        result = connection.execute("SELECT * FROM MARKET_QUOTES")

        market_quote_select = result.fetchall()
        # print(market_quote_select)

        result = connection.execute(""" select c.SYMBOL,c.NAME,MAX(market.PRICE) AS "MAX_QUOTE" from companies c INNER
                                          JOIN MARKET_QUOTES market ON c.ID = market.COMPANY_ID WHERE market.PRICE > 350 GROUP BY c.SYMBOL,c.NAME ORDER BY MAX_QUOTE DESC""")

        joint_result = result.fetchall()
        print(joint_result)
        connection.commit()

        data_to_be_added = [
            (2, 270, 15008000),
            (2, 109, 15507000),
            (2, 250, 16000000),
        ]
        connection.executemany(
            """Insert into market_quotes(COMPANY_ID,PRICE,VOLUME) Values (?,?,?)""",
            data_to_be_added,
        )

        data_to_be_added_failed = [(6, 420, 11009000)]
        marketquote_count_intermediate = connection.execute(
            "select count(*) from market_quotes"
        )

        marketquote_count_intermediate_result = (
            marketquote_count_intermediate.fetchone()
        )
        print(
            f"market_quotes count before failing is {marketquote_count_intermediate_result}"
        )
        connection.executemany(
            """Insert into market_quotes(COMPANY_ID,PRICE,VOLUME) Values (?,?,?)""",
            data_to_be_added_failed,
        )

        connection.close()
    except sqlite3.IntegrityError as error:
        connection.rollback()
        print(f"Transaction rolled back: {error}")

    marketquote_count = connection.execute("select count(*) from market_quotes")

    marketquote_count_result = marketquote_count.fetchone()
    print(f"market_quotes count is {marketquote_count_result}")


def main():
    create_atlas_sql()


if __name__ == "__main__":
    main()
