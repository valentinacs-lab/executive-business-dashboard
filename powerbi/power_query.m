// Power Query (M): cargar los CSV de /data. Cambia la ruta por la de tu carpeta local.
let
    Source = Csv.Document(File.Contents("C:\ruta\data\orders.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"order_date", type date}, {"quantity", Int64.Type}, {"discount", type number},
                                                  {"revenue", type number}, {"cost", type number}, {"gross_profit", type number}})
in
    Typed
// Repite el patrón para customers.csv, products.csv y targets.csv. Crea la tabla Date con CALENDARAUTO().
