<!DOCTYPE html>
<html>
<head>
    <title>XSS Demoddsdd</title>
</head>
<body>

    <h2>Yorum Sistemi</h2>

    <input type="text" id="comment" placeholder="Yorum sssyaz">
    <button onclick="addComment()">Gönsssder</button>

    <div id="comments"></div>

    <script>
        function addComment() {
            const input = document.getElementById("comment").value;

            const p = document.createElement('p');
            p.textContent = input;
            document.getElementById('comments').appendChild(p);
        }
    </script>

</body>
</html>
